"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorCreated
    target = PlaceMonitorTarget()