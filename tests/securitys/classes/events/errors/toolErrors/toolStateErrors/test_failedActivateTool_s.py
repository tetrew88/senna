"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedActivateTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateTool
    target = ToolTarget()
