"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStorageEvent
    target = DomicileMonitorTarget()