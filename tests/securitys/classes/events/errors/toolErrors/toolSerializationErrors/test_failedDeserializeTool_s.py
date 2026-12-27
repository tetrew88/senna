"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedDeserializeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeTool_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeTool

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeTool
    target = ToolTarget()
