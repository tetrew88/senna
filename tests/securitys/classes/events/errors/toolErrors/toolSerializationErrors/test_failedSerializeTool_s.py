"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedSerializeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeTool
    target = ToolTarget()
