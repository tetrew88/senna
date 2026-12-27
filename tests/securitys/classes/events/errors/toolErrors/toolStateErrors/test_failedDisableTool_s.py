"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedDisableTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableTool
    target = ToolTarget()
