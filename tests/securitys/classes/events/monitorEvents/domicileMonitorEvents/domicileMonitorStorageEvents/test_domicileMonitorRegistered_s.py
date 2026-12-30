"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorRegistered
    target = DomicileMonitorTarget()