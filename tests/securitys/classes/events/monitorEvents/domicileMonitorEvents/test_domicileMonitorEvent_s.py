"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorEvent
    target = DomicileMonitorTarget()