"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeToolPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeToolPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeToolPriority
    target = ToolTarget()
