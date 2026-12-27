"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedUnlockTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockTool
    target = ToolTarget()
