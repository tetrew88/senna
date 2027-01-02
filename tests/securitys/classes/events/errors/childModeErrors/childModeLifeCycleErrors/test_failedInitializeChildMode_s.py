"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedInitializeChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeChildMode
    target = ChildModeTarget()
