"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedActivateShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateShortcut
    target = ShortcutTarget()
