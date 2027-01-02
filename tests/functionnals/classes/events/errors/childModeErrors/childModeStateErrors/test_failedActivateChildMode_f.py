"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedActivateChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateChildMode
    target = ChildModeTarget()
