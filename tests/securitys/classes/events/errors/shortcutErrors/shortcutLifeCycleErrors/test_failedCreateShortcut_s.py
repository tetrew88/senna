"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCreateShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateShortcut
    target = ShortcutTarget()
