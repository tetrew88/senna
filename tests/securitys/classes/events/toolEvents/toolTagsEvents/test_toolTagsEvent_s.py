"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTagsEvent
    target = ToolTarget()
