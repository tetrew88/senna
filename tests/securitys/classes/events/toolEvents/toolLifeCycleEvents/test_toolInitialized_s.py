"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolInitialized
    target = ToolTarget()
