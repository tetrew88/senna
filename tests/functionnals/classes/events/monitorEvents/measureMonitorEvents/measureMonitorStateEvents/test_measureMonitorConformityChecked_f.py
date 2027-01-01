"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorConformityChecked
    target = MeasureMonitorTarget()