"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorSaved
    target = DomicileMonitorTarget()