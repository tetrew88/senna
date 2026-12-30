"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorEqualityChecked
    target = DomicileMonitorTarget()