"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitorTimeToLive
    target = PlaceMonitorTarget()