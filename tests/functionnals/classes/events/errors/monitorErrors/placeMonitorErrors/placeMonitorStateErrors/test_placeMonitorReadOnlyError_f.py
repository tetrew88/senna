"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorReadOnlyError
    target = PlaceMonitorTarget()