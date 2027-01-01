"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStateChanged
    target = MeasureMonitorTarget()