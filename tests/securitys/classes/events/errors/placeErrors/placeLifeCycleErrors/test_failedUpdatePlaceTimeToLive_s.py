"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlaceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceTimeToLive
    target = PlaceTarget()