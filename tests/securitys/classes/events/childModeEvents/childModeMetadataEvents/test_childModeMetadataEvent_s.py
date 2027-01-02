"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeMetadataEvent
    target = ChildModeTarget()
