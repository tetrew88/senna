"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedCreatePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePlaceMonitor
    target = PlaceMonitorTarget()