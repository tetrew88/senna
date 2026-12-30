"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSaved
    target = PlaceTarget()