"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModeState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeChildModeState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeChildModeState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeChildModeState
    target = ChildModeTarget()
