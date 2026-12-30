"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSerialized
    target = PlaceTarget()