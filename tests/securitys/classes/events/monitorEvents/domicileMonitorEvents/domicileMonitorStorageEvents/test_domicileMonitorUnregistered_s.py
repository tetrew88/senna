"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorUnregistered
    target = DomicileMonitorTarget()