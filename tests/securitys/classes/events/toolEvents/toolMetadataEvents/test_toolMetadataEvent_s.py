"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolMetadataEvent
    target = ToolTarget()
