"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.invalidShortcutChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidShortcutChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidShortcutChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidShortcutChecksum
    target = ShortcutTarget()
