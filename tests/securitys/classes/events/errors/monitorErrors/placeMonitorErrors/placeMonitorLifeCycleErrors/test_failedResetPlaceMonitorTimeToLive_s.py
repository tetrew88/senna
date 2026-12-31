"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedResetPlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPlaceMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPlaceMonitorTimeToLive
    target = PlaceMonitorTarget()