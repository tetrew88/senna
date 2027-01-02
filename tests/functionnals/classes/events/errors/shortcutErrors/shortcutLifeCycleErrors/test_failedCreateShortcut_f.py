"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCreateShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateShortcut
    target = ShortcutTarget()
