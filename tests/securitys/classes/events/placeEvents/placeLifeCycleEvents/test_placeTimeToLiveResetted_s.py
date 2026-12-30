"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTimeToLiveResetted
    target = PlaceTarget()