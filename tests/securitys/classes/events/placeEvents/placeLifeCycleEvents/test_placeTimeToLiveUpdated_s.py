"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTimeToLiveUpdated
    target = PlaceTarget()