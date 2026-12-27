"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTagRemoved
    target = ToolTarget()
