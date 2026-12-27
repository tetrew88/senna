"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTagAdded
    target = ToolTarget()
