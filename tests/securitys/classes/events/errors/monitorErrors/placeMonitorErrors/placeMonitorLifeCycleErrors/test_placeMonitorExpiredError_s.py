"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.placeMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorExpiredError
    target = PlaceMonitorTarget()