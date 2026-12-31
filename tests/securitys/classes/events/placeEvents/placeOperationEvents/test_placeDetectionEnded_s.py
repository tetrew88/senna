"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDetectionEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDetectionEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDetectionEnded
    target = PlaceTarget()