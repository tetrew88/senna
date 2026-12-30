"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceStorageEvent
    target = PlaceTarget()