"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStorageEvent
    target = MeasureMonitorTarget()