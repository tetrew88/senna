"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStopPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopPlaceMonitor
    target = PlaceMonitorTarget()