"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceOperationEvent
    target = PlaceTarget()