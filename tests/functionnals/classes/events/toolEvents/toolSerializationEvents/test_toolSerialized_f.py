"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolSerialized
    target = ToolTarget()
