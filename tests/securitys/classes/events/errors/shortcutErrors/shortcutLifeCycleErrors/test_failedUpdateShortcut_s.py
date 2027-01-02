"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcut
    target = ShortcutTarget()
