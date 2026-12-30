"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLoaded
    target = PlaceTarget()