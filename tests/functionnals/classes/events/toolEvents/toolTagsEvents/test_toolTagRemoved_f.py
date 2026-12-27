"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTagRemoved
    target = ToolTarget()
