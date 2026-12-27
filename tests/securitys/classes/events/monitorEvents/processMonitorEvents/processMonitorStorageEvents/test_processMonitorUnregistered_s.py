"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorUnregistered
    target = ProcessMonitorTarget()
