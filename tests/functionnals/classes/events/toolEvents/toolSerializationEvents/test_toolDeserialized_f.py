"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolDeserialized
    target = ToolTarget()
