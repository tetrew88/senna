"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.toolSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolSerializationError
    target = ToolTarget()
