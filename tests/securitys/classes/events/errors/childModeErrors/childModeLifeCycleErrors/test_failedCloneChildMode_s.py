"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCloneChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneChildMode
    target = ChildModeTarget()
