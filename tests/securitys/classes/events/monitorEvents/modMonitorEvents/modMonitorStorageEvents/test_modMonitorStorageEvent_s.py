"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStorageEvent
    target = ModMonitorTarget()
