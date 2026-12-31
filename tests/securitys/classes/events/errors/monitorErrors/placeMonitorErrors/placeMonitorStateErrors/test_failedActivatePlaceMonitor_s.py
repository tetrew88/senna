"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedActivatePlaceMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivatePlaceMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivatePlaceMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivatePlaceMonitor
    target = PlaceMonitorTarget()