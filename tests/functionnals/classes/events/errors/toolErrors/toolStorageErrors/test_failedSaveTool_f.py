"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedSaveTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveTool
    target = ToolTarget()
