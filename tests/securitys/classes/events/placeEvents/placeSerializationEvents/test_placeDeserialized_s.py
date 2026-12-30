"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDeserialized
    target = PlaceTarget()