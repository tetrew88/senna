"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedDeleteTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteTool
    target = ToolTarget()
