"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolSerialized
    target = ToolTarget()
