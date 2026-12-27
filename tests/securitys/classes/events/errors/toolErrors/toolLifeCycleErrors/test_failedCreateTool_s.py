"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCreateTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateTool
    target = ToolTarget()
