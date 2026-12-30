"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlaceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceTimeToLive
    target = PlaceTarget()