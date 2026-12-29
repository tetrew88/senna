"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorDiffChecked
    target = EventMonitorTarget()
