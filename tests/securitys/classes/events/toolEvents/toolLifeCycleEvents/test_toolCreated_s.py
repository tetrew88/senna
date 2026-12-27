"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolCreated
    target = ToolTarget()
