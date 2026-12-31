"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorUpdated
    target = PlaceMonitorTarget()