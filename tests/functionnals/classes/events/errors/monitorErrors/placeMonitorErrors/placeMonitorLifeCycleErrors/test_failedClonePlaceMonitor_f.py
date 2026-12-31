"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedClonePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedClonePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedClonePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedClonePlaceMonitor
    target = PlaceMonitorTarget()