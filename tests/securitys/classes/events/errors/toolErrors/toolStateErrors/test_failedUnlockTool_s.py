"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedUnlockTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockTool
    target = ToolTarget()
