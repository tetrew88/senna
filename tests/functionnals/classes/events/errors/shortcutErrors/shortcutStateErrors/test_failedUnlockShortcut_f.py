"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedUnlockShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockShortcut
    target = ShortcutTarget()
