"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitor
    target = PlaceMonitorTarget()