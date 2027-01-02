"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModeState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeChildModeState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeChildModeState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeChildModeState
    target = ChildModeTarget()
