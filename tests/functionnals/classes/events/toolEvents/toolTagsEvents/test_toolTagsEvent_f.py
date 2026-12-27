"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTagsEvent
    target = ToolTarget()
