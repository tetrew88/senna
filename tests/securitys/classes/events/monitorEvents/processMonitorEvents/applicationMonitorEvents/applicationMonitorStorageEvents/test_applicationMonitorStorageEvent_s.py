"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStorageEvent
    target = ApplicationMonitorTarget()
