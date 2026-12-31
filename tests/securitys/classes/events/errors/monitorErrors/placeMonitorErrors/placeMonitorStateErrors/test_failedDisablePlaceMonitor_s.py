"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedDisablePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePlaceMonitor
    target = PlaceMonitorTarget()