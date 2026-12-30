"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSerialized
    target = PlaceTarget()