"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitor
    target = PlaceMonitorTarget()