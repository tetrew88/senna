"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeShortcutState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeShortcutState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeShortcutState
    target = ShortcutTarget()
