"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolDeleted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolDeleted
    target = ToolTarget()
