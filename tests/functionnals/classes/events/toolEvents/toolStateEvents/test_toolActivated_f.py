"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolActivated
    target = ToolTarget()
