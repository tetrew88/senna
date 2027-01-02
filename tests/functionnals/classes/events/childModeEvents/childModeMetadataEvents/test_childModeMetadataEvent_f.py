"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeMetadataEvent
    target = ChildModeTarget()
