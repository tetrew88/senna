"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildMode
    target = ChildModeTarget()
