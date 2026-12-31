"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.failedInspectPlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPlaceMonitor
    target = PlaceMonitorTarget()