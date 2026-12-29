"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorDiffChecked
    target = ApplicationMonitorTarget()
