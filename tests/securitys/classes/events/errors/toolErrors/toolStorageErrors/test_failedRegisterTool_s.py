"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedRegisterTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterTool
    target = ToolTarget()
