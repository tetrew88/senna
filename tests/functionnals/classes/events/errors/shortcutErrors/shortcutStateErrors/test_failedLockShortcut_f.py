"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedLockShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockShortcut
    target = ShortcutTarget()
