"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolUpdated
    target = ToolTarget()
