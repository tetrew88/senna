"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedResetPlaceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPlaceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPlaceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPlaceTimeToLive
    target = PlaceTarget()