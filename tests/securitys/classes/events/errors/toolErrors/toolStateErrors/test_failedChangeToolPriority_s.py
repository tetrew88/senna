"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeToolPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeToolPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeToolPriority
    target = ToolTarget()
