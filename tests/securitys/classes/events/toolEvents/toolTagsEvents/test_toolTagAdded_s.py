"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTagAdded
    target = ToolTarget()
