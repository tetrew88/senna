"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedDisableShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableShortcut
    target = ShortcutTarget()
