"""Props of zm_ep02 (How Do You Say Hello?): the soft puff of breath Sandy blows, and the call lines of Clover's mama."""


def puff(p):
    """Three soft white curls of breath, moving to the right; about 260 wide, centred on (0, 0)."""
    def cloud(x, y, r, o): return (f'<g opacity="{o}"><circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/><circle cx="{x + r * .9:.0f}" cy="{y + r * .2:.0f}" r="{r * .75:.0f}" fill="#ffffff"/>'
                                   f'<circle cx="{x - r * .8:.0f}" cy="{y + r * .25:.0f}" r="{r * .65:.0f}" fill="#ffffff"/></g>')
    line = lambda y, a, b: f'<path d="M{a} {y} q{(b - a) / 2:.0f} -26 {b - a} 0" stroke="#ffffff" stroke-width="12" stroke-linecap="round" fill="none" opacity=".9"/>'
    return line(-46, -130, -20) + line(52, -120, 0) + cloud(-70, 4, 24, .85) + cloud(0, -4, 34, .92) + cloud(92, 2, 46, .96)


def calls(p):
    """Four curved call lines that open to the left (Mama's baa)."""
    return "".join(f'<path d="M{-40 * k} {-34 - 24 * k} Q{-40 * k - 34 - 10 * k} 0 {-40 * k} {34 + 24 * k}" stroke="#ffd23f" stroke-width="16" stroke-linecap="round" fill="none"/>' for k in range(1, 4))
