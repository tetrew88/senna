"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.failedMoveShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveShortcut
    target = ShortcutTarget()
