from request_constructor import construct
from groups import *


def main():
    pa = Payload('a', ['a1', 'a2'])
    pb = Payload('b', ['b1', 'b2', 'b3'])
    pc = Payload('c', ['c1', 'c2', 'c3', 'c4'])
    pd = Payload('d', ['d1', 'd2', 'd3'])
    pe = Payload('e', ['e1', 'e2', 'e3'])
    pf = Payload('f', ['f1', 'f2', 'f3'])
    pg = Payload('g', ['g1', 'g2', 'g3', 'g4'])
    ph = Payload('h', ['h1', 'h2', 'h3'])
    pi = Payload('i', ['i1', 'i2', 'i3', 'i3'])
    pj = Payload('j', ['j1', 'j2', 'j3', 'j4', 'j5'])
    pk = Payload('k', ['k1', 'k2', 'k3'])
    pl = Payload('l', ['l1', 'l2'])

    g1 = Group(GroupIterationType.ALL_COMBINATIONS, [pa, pb, pc, pd, pe, pf])
    g2 = Group(GroupIterationType.PARALLEL, [pg, ph, pi, pj, pk, pl])
    ga = Group(GroupIterationType.PARALLEL, [g1, g2])

    construct("{a} {b} {c} {d} {e} {f} {g} {h} {i} {j} {k} {l}", ga)


if __name__ == '__main__':
    main()

