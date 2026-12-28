"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMetadataEvent
    target = ModTarget()
