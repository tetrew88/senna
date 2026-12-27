"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolCloned
    target = ToolTarget()
