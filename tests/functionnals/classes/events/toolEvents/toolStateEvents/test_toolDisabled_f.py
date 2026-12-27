"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolDisabled
    target = ToolTarget()
