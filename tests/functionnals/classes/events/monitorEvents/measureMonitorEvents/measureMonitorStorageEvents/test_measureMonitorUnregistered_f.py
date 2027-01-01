"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorUnregistered
    target = MeasureMonitorTarget()