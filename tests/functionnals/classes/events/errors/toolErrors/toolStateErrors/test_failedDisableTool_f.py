"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedDisableTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableTool
    target = ToolTarget()
