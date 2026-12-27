"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCloneTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneTool
    target = ToolTarget()
