"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceActivated
    target = PlaceTarget()