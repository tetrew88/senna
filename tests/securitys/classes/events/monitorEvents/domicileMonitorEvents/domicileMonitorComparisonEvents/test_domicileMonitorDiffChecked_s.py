"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorDiffChecked
    target = DomicileMonitorTarget()