"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStorageEvent
    target = DomicileMonitorTarget()