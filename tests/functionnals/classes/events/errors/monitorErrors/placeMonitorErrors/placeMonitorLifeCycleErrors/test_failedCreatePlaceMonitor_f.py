"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedCreatePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePlaceMonitor
    target = PlaceMonitorTarget()