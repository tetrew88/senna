"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeTypeChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTypeChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTypeChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTypeChanged
    target = PlaceTarget()