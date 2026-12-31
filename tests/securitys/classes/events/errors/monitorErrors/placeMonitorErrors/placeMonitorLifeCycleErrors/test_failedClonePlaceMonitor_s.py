"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedClonePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePlaceMonitor
    target = PlaceMonitorTarget()