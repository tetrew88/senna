"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolUpdated
    target = ToolTarget()
