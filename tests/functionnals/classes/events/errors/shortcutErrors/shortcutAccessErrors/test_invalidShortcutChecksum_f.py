"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.invalidShortcutChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidShortcutChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidShortcutChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidShortcutChecksum
    target = ShortcutTarget()
