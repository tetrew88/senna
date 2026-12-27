"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCreateTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateTool
    target = ToolTarget()
