"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceStorageEvent
    target = PlaceTarget()