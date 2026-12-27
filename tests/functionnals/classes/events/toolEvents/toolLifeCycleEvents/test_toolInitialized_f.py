"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolInitialized
    target = ToolTarget()
