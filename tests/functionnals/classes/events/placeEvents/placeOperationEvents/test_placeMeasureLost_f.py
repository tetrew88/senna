"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeMeasureLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMeasureLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMeasureLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMeasureLost
    target = PlaceTarget()