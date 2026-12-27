"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedRegisterTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterTool
    target = ToolTarget()
