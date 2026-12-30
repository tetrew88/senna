"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceOperationEvent
    target = PlaceTarget()