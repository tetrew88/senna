"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorInspected
    target = DomicileMonitorTarget()