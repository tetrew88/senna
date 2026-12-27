"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolCreated
    target = ToolTarget()
