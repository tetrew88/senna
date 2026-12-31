"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedActivatePlaceMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePlaceMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePlaceMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePlaceMonitor
    target = PlaceMonitorTarget()