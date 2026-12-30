"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceUnregistered
    target = PlaceTarget()