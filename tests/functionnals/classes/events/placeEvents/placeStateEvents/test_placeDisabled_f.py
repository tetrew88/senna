"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDisabled
    target = PlaceTarget()