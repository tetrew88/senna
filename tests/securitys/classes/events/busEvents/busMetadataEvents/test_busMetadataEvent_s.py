"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusMetadataEvent
    target = BusTarget()
