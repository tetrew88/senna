"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorComparisonEvents.domicileMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorDiffChecked
    target = DomicileMonitorTarget()