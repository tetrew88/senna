"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDetectionLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDetectionLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDetectionLost
    target = PlaceTarget()