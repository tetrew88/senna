"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorComparisonEvent
    target = DomicileMonitorTarget()