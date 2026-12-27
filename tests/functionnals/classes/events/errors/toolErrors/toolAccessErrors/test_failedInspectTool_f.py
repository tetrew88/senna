"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedInspectTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectTool
    target = ToolTarget()
