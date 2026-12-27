"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedSerializeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeTool_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeTool

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeTool
    target = ToolTarget()
