"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMetadataEvent
    target = PlaceTarget()