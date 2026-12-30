"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceStateEvent
    target = PlaceTarget()