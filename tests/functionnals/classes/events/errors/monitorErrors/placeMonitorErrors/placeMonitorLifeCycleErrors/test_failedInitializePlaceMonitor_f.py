"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedInitializePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePlaceMonitor
    target = PlaceMonitorTarget()