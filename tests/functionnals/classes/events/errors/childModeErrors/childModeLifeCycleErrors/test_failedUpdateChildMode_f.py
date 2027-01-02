"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildMode
    target = ChildModeTarget()
