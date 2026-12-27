"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolDeserialized
    target = ToolTarget()
