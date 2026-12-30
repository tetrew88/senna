"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSaved
    target = PlaceTarget()