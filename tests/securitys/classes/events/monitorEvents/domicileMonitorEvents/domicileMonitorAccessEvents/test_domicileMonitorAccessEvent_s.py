"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorAccessEvent
    target = DomicileMonitorTarget()