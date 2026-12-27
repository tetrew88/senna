"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedInitializeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeTool
    target = ToolTarget()
