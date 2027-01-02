"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedInitializeShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeShortcut
    target = ShortcutTarget()
