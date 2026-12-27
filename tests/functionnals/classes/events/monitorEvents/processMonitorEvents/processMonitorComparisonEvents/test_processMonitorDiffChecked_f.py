"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorDiffChecked
    target = ProcessMonitorTarget()
