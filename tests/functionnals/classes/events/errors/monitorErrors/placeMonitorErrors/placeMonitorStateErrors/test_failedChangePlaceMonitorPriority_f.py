"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlaceMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlaceMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlaceMonitorPriority
    target = PlaceMonitorTarget()