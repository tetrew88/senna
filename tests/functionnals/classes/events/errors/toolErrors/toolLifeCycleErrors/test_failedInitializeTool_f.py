"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedInitializeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeTool
    target = ToolTarget()
