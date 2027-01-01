"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorRegistered
    target = MeasureMonitorTarget()