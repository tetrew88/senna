"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeTypeChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTypeChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTypeChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTypeChanged
    target = PlaceTarget()