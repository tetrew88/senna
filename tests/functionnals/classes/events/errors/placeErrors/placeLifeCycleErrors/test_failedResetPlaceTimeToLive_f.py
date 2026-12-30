"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedResetPlaceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPlaceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPlaceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPlaceTimeToLive
    target = PlaceTarget()