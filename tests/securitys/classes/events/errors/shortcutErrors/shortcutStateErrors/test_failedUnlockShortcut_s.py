"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedUnlockShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockShortcut
    target = ShortcutTarget()
