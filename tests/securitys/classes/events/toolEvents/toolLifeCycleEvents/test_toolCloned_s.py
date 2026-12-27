"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolCloned
    target = ToolTarget()
