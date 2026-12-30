"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceConformityChecked
    target = PlaceTarget()