"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDeserialized
    target = PlaceTarget()