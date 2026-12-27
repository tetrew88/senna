"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedLoadTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadTool
    target = ToolTarget()
