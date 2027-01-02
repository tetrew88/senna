"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCreateChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateChildMode
    target = ChildModeTarget()
