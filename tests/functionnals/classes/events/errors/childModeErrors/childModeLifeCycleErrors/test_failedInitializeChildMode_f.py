"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedInitializeChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeChildMode
    target = ChildModeTarget()
