#!/usr/bin/env python3
"""Finite checks for phase-uncertain search. Run with Python 3 and NumPy.

These are numerical checks of specified finite instances, not a proof of any
uniform success bound or an exhaustive verification of adaptive algorithms.
"""
import itertools
import math

import numpy as np

ATOL = 2e-10
H = np.array([[1, -1], [1, 1]], dtype=complex) / np.sqrt(2)
B = np.array([[1, 2 * np.sqrt(2)], [2 * np.sqrt(2), -1]], dtype=complex) / 3


def equal(x, y, label=""):
    err = np.max(np.abs(np.asarray(x) - np.asarray(y)))
    if not np.isfinite(err) or err > ATOL:
        raise AssertionError(f"{label}: error {err:.3g}")


def unitary(a):
    equal(a.conj().T @ a, np.eye(len(a)), "unitarity")


def local(z):
    a = (1 + z) / 2
    beta = (z - 1) / 2
    return np.array([
        [-a, -beta, 0],
        [beta / 3, a / 3, B[0, 1] / z],
        [B[1, 0] * beta, B[1, 0] * a, -1 / (3 * z)],
    ], dtype=complex)


def marked_eigenvector(z):
    # Fix witness coordinate to 1, then calculate baseline and cavity.
    b = -(z - 1) / (3 + z)
    after_a = (z - 1) * b / 2 + (1 + z) / 2
    v = B[1, 0] * after_a / (1 + 1 / (3 * z))
    f = np.array([b, 1, v], dtype=complex)
    return f / np.linalg.norm(f)


def full_walk(d, gcount, mark, z, sign=1, reference=None, global_phase=1):
    """Build a complete padded logical walk; each call routes to an address.

    sign=1 means m forward and one inverse call; sign=-1 reverses directions.
    reference=None means genuine controlled ports. Otherwise every logical row
    routes to either its active address or reference (ordinary query).
    """
    m = (d + gcount - 1) // gcount
    padded = gcount * m
    n = gcount + 2 * padded
    baselines = np.arange(gcount)
    witness = np.arange(gcount, gcount + padded)
    cavity = witness + padded
    a = np.eye(n, dtype=complex)
    calls = [0, 0]

    # This is the restriction of query routing to clean address scratch:
    # compute the chosen address into scratch, apply the physical phase
    # (conditional on enable for controlled calls), then uncompute it.
    def port(active, direction):
        idx_to_address = np.zeros(n, dtype=int)
        enabled = np.zeros(n, dtype=bool)
        for row, address in active:
            if address < d:  # dummy addresses are bypasses
                idx_to_address[row] = address
                enabled[row] = True
        if reference is not None:
            idx_to_address[~enabled] = reference
            enabled[:] = True
        calls[int(direction < 0)] += 1
        physical = np.full(d, global_phase, dtype=complex)
        if mark is not None:
            physical[mark] *= z
        diag = np.ones(n, dtype=complex)
        diag[enabled] = physical[idx_to_address[enabled]] ** direction
        return np.diag(diag)

    for t in range(m):
        h = np.eye(n, dtype=complex)
        active = []
        for g in range(gcount):
            j = g * m + t
            idx = [baselines[g], witness[j]]
            h[np.ix_(idx, idx)] = H
            active.append((witness[j], j))
        a = h.conj().T @ port(active, sign) @ h @ a

    mixer = np.eye(n, dtype=complex)
    mixer[baselines, baselines] = -1
    for j in range(padded):
        idx = [witness[j], cavity[j]]
        mixer[np.ix_(idx, idx)] = B
    matrix = mixer @ port(zip(cavity, range(padded)), -sign) @ a
    s = np.zeros(n, dtype=complex)
    s[baselines] = 1 / np.sqrt(gcount)
    walk = (np.eye(n) - 2 * np.outer(s, s.conj())) @ matrix
    assert calls == ([m, 1] if sign == 1 else [1, m])
    return matrix, walk, s, witness, cavity, m


def expected_full(d, gcount, mark, z):
    m = (d + gcount - 1) // gcount
    padded = gcount * m
    n = gcount + 2 * padded
    mat = np.zeros((n, n), dtype=complex)
    for g in range(gcount):
        mat[g, g] = -1
    for j in range(padded):
        idx = [gcount + j, gcount + padded + j]
        mat[np.ix_(idx, idx)] = B
    if mark is not None:
        idx = [mark // m, gcount + mark, gcount + padded + mark]
        mat[np.ix_(idx, idx)] = local(z)
    return mat


def check_grouped():
    cases, reference_cases = 0, 0
    for d, g in [(2, 1), (4, 2), (5, 3), (7, 4), (8, 8), (17, 5)]:
        for mark in [None, *range(d)]:
            for theta in [np.pi / 3, 1.7, np.pi, 4.2, 5 * np.pi / 3]:
                for sign in [1, -1]:
                    z = np.exp(1j * theta)
                    mtx, walk, s, w, v, m = full_walk(d, g, mark, z, sign)
                    equal(mtx, expected_full(d, g, mark, z ** sign), "global block")
                    unitary(walk)
                    if mark is None:
                        equal(walk @ s, s, "null invariance")
                    else:
                        other = np.concatenate([w[w != w[mark]], v[v != v[mark]]])
                        state = s.copy()
                        for _ in range(12):
                            equal(state[other], 0, "wrong or padded witness")
                            state = walk @ state
                    # Use a reference deliberately different from mark.
                    reference = 0 if mark != 0 else 1
                    p = np.exp(0.39j)
                    mtx_r, walk_r, *_ = full_walk(
                        d, g, mark, z, sign, reference, p
                    )
                    equal(mtx_r, p ** (sign * (m - 1)) * mtx, "ordinary matrix")
                    equal(walk_r, p ** (sign * (m - 1)) * walk, "ordinary walk")
                    cases += 1
                    reference_cases += 1
    print(f"global grouped + padding: {cases} cases; "
          f"ordinary-reference equivalence: {reference_cases} cases")



def check_comparators():
    """For d>=3, validate candidate-versus-two-address ordinary tests."""
    cases = 0
    min_mark_accept = 1.
    plus = np.array([1, 1], complex) / np.sqrt(2)
    minus = np.array([1, -1], complex) / np.sqrt(2)
    for d in [3, 4, 7]:
        for mark in [None, *range(d)]:
            for candidate in range(d):
                others = [j for j in range(d) if j != candidate][:2]
                for theta in np.linspace(np.pi/3, 5*np.pi/3, 31):
                    physical = np.full(d, np.exp(0.39j), dtype=complex)
                    if mark is not None:
                        physical[mark] *= np.exp(1j*theta)
                    for sign in [1, -1]:
                        p_minus = [
                            abs(np.vdot(minus, physical[[candidate, comp]]**sign*plus))**2
                            for comp in others
                        ]
                        p_accept = np.prod([1-(1-p)**5 for p in p_minus])
                        if candidate == mark:
                            assert min(p_minus) >= 0.25 - ATOL
                            min_mark_accept = min(min_mark_accept, p_accept)
                        else:
                            equal(p_accept, 0, "ordinary comparison false positive")
                        cases += 1
    equal(min_mark_accept, (1-(3/4)**5)**2, "ordinary comparison lower bound")
    print(f"ordinary candidate validation: {cases} cases; "
          f"min true accept with 5 tests per comparator={min_mark_accept:.9f}")

def reduced(theta, g):
    mtx = np.zeros((4, 4), dtype=complex)
    mtx[0, 0] = -1
    mtx[1:, 1:] = local(np.exp(1j * theta))
    s = np.array([np.sqrt(1 - 1 / g), 1 / np.sqrt(g), 0, 0])
    return (np.eye(4) - 2 * np.outer(s, s)) @ mtx, s


def random_time_mean(walk, s, jmax):
    # Average exactly the finite geometric sequence via spectral coordinates.
    eig, vec = np.linalg.eig(walk)
    coeff = np.linalg.solve(vec, s)
    overlaps = vec[2:, :].conj().T @ vec[2:, :]
    delta = np.angle(eig[:, None].conj() * eig[None, :])
    geom = (np.exp(1j * jmax * delta / 2)
            * np.sinc((jmax + 1) * delta / (2 * np.pi))
            / np.sinc(delta / (2 * np.pi)))
    return np.einsum("i,ij,ij,j->", coeff.conj(), overlaps, geom, coeff).real


def check_spectral():
    rng = np.random.default_rng(2349)
    angles = np.concatenate([
        np.linspace(np.pi / 3, 5 * np.pi / 3, 601),
        rng.uniform(np.pi / 3, 5 * np.pi / 3, 32),
    ])
    min_q, min_gap, min_mean = 1., 2., 1.
    worst = None
    for theta in angles:
        z = np.exp(1j * theta)
        mat = local(z)
        unitary(mat)
        f = marked_eigenvector(z)
        equal(mat @ f, f, "exact resonance")
        q = abs(f[0])
        equal(q ** 2, (1 - np.cos(theta)) / (10 + 2 * np.cos(theta)), "q^2")
        eig = np.linalg.eigvals(mat)
        equal(np.prod(eig), 1, "determinant")
        equal(sum(eig), -(1 + 2 * np.cos(theta)) / 3, "trace")
        distances = np.sort(abs(eig - 1))
        equal(distances[0], 0, "+1 eigenvalue")
        min_q = min(min_q, q)
        min_gap = min(min_gap, distances[1])
        for g in [2, 3, 4, 8, 16, 32, 64, 128, 256, 1024, 4096, 10**6]:
            walk, s = reduced(theta, g)
            jmax = math.ceil(12 * math.sqrt(g))
            mean = random_time_mean(walk, s, jmax)
            if mean < min_mean:
                min_mean, worst = mean, (g, theta)
            if g <= 8:
                # Directly iterate the whole time interval, including jmax.
                state = s.copy()
                direct = 0.
                for _ in range(jmax+1):
                    direct += np.linalg.norm(state[2:])**2
                    state = walk @ state
                equal(mean, direct / (jmax+1), "random-time average")
    assert min_q >= 1 / np.sqrt(22) - ATOL
    assert min_gap >= np.sqrt(8 / 3) - ATOL
    assert min_mean > 0.35
    print(f"local resonance: {len(angles)} phases; min q={min_q:.9f}; "
          f"min spectral gap={min_gap:.9f}")
    print(f"random-time mean: {len(angles)*12} instances; min={min_mean:.9f}; "
          f"at G={worst[0]}, theta={worst[1]:.9f}")


def candidate_counts(d, repeats=5):
    """Illustrative finite planner: use 5 trials, ceil(12 sqrt(G)) steps.

    The caps are exact for this planner. Uniform asymptotic success follows
    from the proof, not this planner's numerical grid.
    """
    # Five single-direction phase tests per address meet >2/3 success since
    # each test flags the mark with probability at least 1/4.
    yield ("scan", 0, 5 * d, 0)
    D = 1 << (d - 1).bit_length()
    g = 2
    while g <= D:
        m = D // g
        jmax = math.ceil(12 * math.sqrt(g))
        yield ("walk", g, repeats * m * jmax, repeats * jmax)
        g *= 2


def check_caps():
    ncases = 0
    for d in range(2, 130):
        # Using exact worst-case max counts, return only candidates within
        # both caps; the larger budget is allotted to the majority direction.
        candidates = list(candidate_counts(d))
        for f, k in itertools.product([0, 1, 9, 30, 100, 600, 3000], repeat=2):
            for mode, g, heavy, light in candidates:
                counts = (heavy, light) if f >= k else (light, heavy)
                if counts[0] <= f and counts[1] <= k:
                    ncases += 1
                    if g:
                        D = 1 << (d - 1).bit_length()
                        j = math.ceil(12 * math.sqrt(g))
                        assert D % g == 0
                        assert heavy == 5 * (D // g) * j and light == 5 * j
                    else:
                        assert mode == "scan" and light == 0 and heavy == 5 * d
    scan_success = 1 - (3 / 4)**5
    assert scan_success > 2 / 3
    print(f"hard cap candidates (both orderings): {ncases}; "
          f"ideal scan bound={scan_success:.9f}")


def randunit(rng, d):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, _ = np.linalg.qr(z)
    return q


def fourier_apply(state, projectors, signs):
    """Exact finite Fourier representation; integer support, no circular wrap."""
    u = state.copy()
    for p, sign in zip(projectors, signs):
        hit = u @ p.T
        u = u - hit
        if sign == 1:
            equal(hit[-1], 0, "counter upper boundary")
            u[1:] += hit[:-1]
        else:
            equal(hit[0], 0, "counter lower boundary")
            u[:-1] += hit[1:]
    return u


def check_block(psi, projectors, sign):
    L = len(projectors)
    a = psi.copy()
    S = 0.
    loss = 0.
    for p in projectors:
        hit = p @ a
        S += np.linalg.norm(p @ psi)**2
        loss += np.linalg.norm(hit)**2
        a -= hit
    delta = 1 - np.vdot(psi, a)
    r = 1 - np.linalg.norm(a)**2
    equal(r, loss, "product loss telescope")
    assert abs(delta) <= np.sqrt(S * max(0., r)) + ATOL
    assert r <= 2 * delta.real + ATOL
    full = np.zeros((2*L+1, len(psi)), dtype=complex)
    full[L] = psi
    state = fourier_apply(full, projectors, [sign]*L)
    equal(state[L], a, "zero mode")
    equal(np.linalg.norm(state)**2, 1, "purified norm")
    dist2 = np.linalg.norm(state-full)**2
    equal(dist2, 2 * delta.real, "block distance")
    assert dist2 <= 4 * S + ATOL
    return S, dist2


def check_counter():
    rng = np.random.default_rng(6119)
    ncases = 0
    for d in [2, 3, 5, 8]:
        n = 2 * d  # active address plus inactive sector
        for L in [1, 3, 9]:
            for _ in range(10):
                psi = rng.normal(size=n) + 1j*rng.normal(size=n)
                psi /= np.linalg.norm(psi)
                bases = [randunit(rng, n)[:, :d] for _ in range(L)]
                activity = sum(np.linalg.norm(b.conj().T @ psi)**2 for b in bases)
                for sign in [1, -1]:
                    sum_S = 0.
                    for x in range(d):
                        ps = [np.outer(b[:, x], b[:, x].conj()) for b in bases]
                        S, _ = check_block(psi, ps, sign)
                        sum_S += S
                        ncases += 1
                    equal(sum_S, activity, "sum of null activities")

    # Mixed schedule with two immutable classical records leaves the same
    # physical history caps after padding. This is a sample of the active
    # branch accounting, not a simulation of every adaptive measurement.
    d, fcap, kcap = 4, 3, 2
    weights = np.array([0.35, 0.65])
    # The three forward blocks contain fcap slots each, with K singleton
    # inverse slots interleaved. Both histories respect their actual caps.
    signs = [1, 1, 1, -1, 1, 1, 1, -1, 1, 1, 1]
    active = np.array([
        [1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0],  # F,F,I,F
        [0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0],  # I,F,I
    ], dtype=bool)
    directions = np.asarray(signs)
    assert np.all(active[:, directions == 1].sum(axis=1) <= fcap)
    assert np.all(active[:, directions == -1].sum(axis=1) <= kcap)
    n = 2 * d
    psi = np.concatenate([
        np.sqrt(w) * randunit(rng, d)[:, 0] for w in weights
    ])
    sum_sf, sum_si, sum_dist2 = 0., 0., 0.
    bases = [[randunit(rng, d) for _ in signs] for _ in weights]
    for x in range(d):
        ps = []
        for t, sign in enumerate(signs):
            pt = np.zeros((n, n), dtype=complex)
            for branch, row in enumerate(active):
                if row[t]:
                    u = bases[branch][t][:, x]
                    pt[branch*d:(branch+1)*d, branch*d:(branch+1)*d] = np.outer(u, u.conj())
            ps.append(pt)
            v = np.linalg.norm(pt @ psi)**2
            if sign == 1:
                sum_sf += v
            else:
                sum_si += v
        zero = np.zeros((2*len(signs)+1, n), dtype=complex)
        zero[len(signs)] = psi
        state = fourier_apply(zero, ps, signs)
        sum_dist2 += np.linalg.norm(state-zero)**2
    expected_f = weights @ active[:, directions == 1].sum(axis=1)
    expected_i = weights @ active[:, directions == -1].sum(axis=1)
    equal(sum_sf, expected_f, "padded forward activity")
    equal(sum_si, expected_i, "padded inverse activity")
    bound = 2 * (np.sqrt(fcap*(kcap+1)/d) + kcap/np.sqrt(d))
    assert np.sqrt(sum_dist2 / d) <= bound + ATOL
    print(f"Fourier blocks: {ncases} cases; padded records active "
          f"F={sum_sf:.6f}, K={sum_si:.6f} under hard caps ({fcap},{kcap})")


def exterior(d):
    state = np.zeros([d] * d, dtype=complex)
    for p in itertools.permutations(range(d)):
        inversions = sum(p[i] > p[j] for i in range(d) for j in range(i+1, d))
        state[p] = (-1)**inversions / np.sqrt(math.factorial(d))
    return state


def check_exterior():
    rng = np.random.default_rng(995)
    cases = 0
    # Ordinary lookup: several logical states may point to the same physical
    # slot. The last logical row bypasses to reference slot 0.
    for d in [2, 3, 4]:
        V = randunit(rng, d)
        s = randunit(rng, d+1)[:, 0]
        known = randunit(rng, d+1)
        for defect in [False, True]:
            phases = np.full(d, np.exp(0.43j), dtype=complex)
            if defect:
                phases[1] *= np.exp(2.13j)
            U = V @ np.diag(phases) @ V.conj().T
            route = [*range(d), 0]
            physical = s[:, None] * exterior(d).reshape(1, -1)
            for sign in [1, -1, 1]:
                op = U if sign == 1 else U.conj().T
                for row, slot in enumerate(route):
                    data = physical[row].reshape([d]*d).swapaxes(0, slot)
                    data = np.tensordot(op, data, axes=(1, 0))
                    physical[row] = data.swapaxes(0, slot).reshape(-1)
                physical = known @ physical
            reduced_data = physical @ physical.conj().T
            mixture = np.zeros_like(reduced_data)
            for p in itertools.permutations(range(d)):
                state = s.copy()
                for sign in [1, -1, 1]:
                    state = known @ ((phases[np.array(p)[route]]**sign) * state)
                mixture += np.outer(state, state.conj()) / math.factorial(d)
            equal(reduced_data, mixture, "exterior diagonal mixture")
            cases += 1
    print(f"exterior ordinary routing / permutation mixture: {cases} cases")


def main():
    check_grouped()
    check_comparators()
    check_spectral()
    check_caps()
    check_counter()
    check_exterior()
    print("All finite numerical checks passed.")


if __name__ == "__main__":
    main()
