import unittest

from tools.lint.hover_reflow_lint import findings


class HoverReflow(unittest.TestCase):
    def test_known_bad_live_rule(self):  # the 03/12 jitter, verbatim from assets/motion.css
        self.assertTrue(findings('[data-motion-target][data-motion-active] .reg-t{font-weight:660}'))
        self.assertTrue(findings('.toc a:hover{letter-spacing:.02em}'))

    def test_paint_only_hover_passes(self):
        self.assertFalse(findings('.toc a:hover{color:red;background:var(--x);transform:translateX(2px)}'))
        self.assertFalse(findings('.reg-row[data-motion-target] .reg-t{font-weight:620}'))
        self.assertFalse(findings('.toc a:hover{font-variant-numeric:tabular-nums}'))
        self.assertFalse(findings('.term:hover::after, .term:focus-visible::after{font:12px serif}'))


if __name__ == '__main__':
    unittest.main()
