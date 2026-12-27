"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedUnregisterTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterTool
    target = ToolTarget()
