"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorDisabled
    target = MeasureMonitorTarget()