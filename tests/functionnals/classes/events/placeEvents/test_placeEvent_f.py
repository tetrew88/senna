"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceEvent
    target = PlaceTarget()