"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorComparisonEvents.processMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorComparisonEvent
    target = ProcessMonitorTarget()
