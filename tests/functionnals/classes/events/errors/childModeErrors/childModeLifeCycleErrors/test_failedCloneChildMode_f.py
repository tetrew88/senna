"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCloneChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneChildMode
    target = ChildModeTarget()
