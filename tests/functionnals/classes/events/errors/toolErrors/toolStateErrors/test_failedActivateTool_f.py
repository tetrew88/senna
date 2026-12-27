"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedActivateTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateTool
    target = ToolTarget()
