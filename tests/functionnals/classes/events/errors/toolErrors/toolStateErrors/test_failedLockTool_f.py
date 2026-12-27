"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedLockTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockTool
    target = ToolTarget()
