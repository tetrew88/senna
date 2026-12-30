"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorOperationEvent
    target = DomicileMonitorTarget()