"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedUpdateTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTool
    target = ToolTarget()
