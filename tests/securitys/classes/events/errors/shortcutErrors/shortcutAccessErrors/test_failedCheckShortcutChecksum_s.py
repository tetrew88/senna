"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedCheckShortcutChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckShortcutChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckShortcutChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckShortcutChecksum
    target = ShortcutTarget()
