"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceAccessEvent
    target = PlaceTarget()