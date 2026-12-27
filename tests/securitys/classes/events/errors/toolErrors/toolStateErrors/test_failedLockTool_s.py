"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedLockTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockTool
    target = ToolTarget()
