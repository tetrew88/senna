"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedDeserializeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeTool
    target = ToolTarget()
