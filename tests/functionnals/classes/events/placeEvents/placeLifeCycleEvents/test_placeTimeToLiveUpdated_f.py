"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTimeToLiveUpdated
    target = PlaceTarget()