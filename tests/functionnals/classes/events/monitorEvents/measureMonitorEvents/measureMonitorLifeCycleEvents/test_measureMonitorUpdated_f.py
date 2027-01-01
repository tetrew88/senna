"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorUpdated
    target = MeasureMonitorTarget()