"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedSaveTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveTool
    target = ToolTarget()
