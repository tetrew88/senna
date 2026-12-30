"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorSerializationEvent
    target = DomicileMonitorTarget()