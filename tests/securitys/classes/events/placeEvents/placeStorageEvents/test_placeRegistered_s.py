"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceRegistered
    target = PlaceTarget()