"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeToolState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeToolState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeToolState
    target = ToolTarget()
