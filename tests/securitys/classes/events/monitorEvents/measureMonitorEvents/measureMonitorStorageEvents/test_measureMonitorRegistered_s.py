"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorRegistered
    target = MeasureMonitorTarget()