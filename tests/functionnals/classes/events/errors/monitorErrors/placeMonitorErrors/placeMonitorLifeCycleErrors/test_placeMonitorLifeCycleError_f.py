"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.placeMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorLifeCycleError
    target = PlaceMonitorTarget()