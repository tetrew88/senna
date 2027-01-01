"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorUnregistered
    target = MeasureMonitorTarget()