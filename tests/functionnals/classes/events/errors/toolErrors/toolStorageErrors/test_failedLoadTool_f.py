"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedLoadTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadTool
    target = ToolTarget()
