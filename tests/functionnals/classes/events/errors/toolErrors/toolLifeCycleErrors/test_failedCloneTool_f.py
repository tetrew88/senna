"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCloneTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneTool
    target = ToolTarget()
