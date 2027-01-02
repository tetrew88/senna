"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedDisableChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableChildMode
    target = ChildModeTarget()
