"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMetadataEvent
    target = PlaceTarget()