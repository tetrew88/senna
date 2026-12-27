"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeToolState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeToolState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeToolState
    target = ToolTarget()
