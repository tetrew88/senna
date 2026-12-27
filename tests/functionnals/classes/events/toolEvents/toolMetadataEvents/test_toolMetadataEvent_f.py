"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolMetadataEvent
    target = ToolTarget()
