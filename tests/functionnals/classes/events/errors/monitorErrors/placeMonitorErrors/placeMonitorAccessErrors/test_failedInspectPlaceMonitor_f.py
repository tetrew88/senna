"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.failedInspectPlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPlaceMonitor
    target = PlaceMonitorTarget()