"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStorageEvent
    target = MonitorTarget()
