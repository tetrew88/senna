"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.placeMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorExpiredError
    target = PlaceMonitorTarget()