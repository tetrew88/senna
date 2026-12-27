"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedDeleteTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeleteTool
    target = ToolTarget()
