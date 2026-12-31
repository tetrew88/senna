"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDetectionStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDetectionStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDetectionStarted
    target = PlaceTarget()