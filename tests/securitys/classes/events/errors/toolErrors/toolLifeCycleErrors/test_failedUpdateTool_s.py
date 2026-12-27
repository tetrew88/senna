"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedUpdateTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTool
    target = ToolTarget()
