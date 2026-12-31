"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStopPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopPlaceMonitor
    target = PlaceMonitorTarget()