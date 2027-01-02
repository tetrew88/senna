"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedDisableShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableShortcut
    target = ShortcutTarget()
