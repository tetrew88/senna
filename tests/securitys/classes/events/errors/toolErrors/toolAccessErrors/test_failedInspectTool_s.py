"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedInspectTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectTool
    target = ToolTarget()
