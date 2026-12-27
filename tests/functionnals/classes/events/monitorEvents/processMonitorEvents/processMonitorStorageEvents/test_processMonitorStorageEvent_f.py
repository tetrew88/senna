"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStorageEvent
    target = ProcessMonitorTarget()
