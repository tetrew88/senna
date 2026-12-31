"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDetectionStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDetectionStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDetectionStarted
    target = PlaceTarget()