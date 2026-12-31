"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedInitializePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePlaceMonitor
    target = PlaceMonitorTarget()