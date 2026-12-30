"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceActivated
    target = PlaceTarget()