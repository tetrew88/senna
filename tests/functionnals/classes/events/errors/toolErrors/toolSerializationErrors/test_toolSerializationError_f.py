"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.toolSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolSerializationError
    target = ToolTarget()
