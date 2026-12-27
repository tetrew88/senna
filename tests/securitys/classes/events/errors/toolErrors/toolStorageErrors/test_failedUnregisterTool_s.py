"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedUnregisterTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterTool
    target = ToolTarget()
