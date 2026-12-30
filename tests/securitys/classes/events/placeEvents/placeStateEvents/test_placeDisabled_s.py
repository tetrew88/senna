"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceDisabled
    target = PlaceTarget()