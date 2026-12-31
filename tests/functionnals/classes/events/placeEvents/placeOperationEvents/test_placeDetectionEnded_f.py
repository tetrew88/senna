"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDetectionEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDetectionEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDetectionEnded
    target = PlaceTarget()