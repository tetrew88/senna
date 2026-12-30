"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorEqualityChecked
    target = DomicileMonitorTarget()