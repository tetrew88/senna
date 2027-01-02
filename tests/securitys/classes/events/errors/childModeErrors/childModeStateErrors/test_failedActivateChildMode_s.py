"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedActivateChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateChildMode
    target = ChildModeTarget()
