"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorComparisonEvent
    target = DomicileMonitorTarget()