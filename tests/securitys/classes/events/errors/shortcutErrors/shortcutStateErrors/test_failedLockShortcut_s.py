"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedLockShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockShortcut
    target = ShortcutTarget()
