"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeMeasureChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMeasureChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMeasureChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMeasureChanged
    target = PlaceTarget()