"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCloneShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneShortcut
    target = ShortcutTarget()
