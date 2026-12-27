"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorRegistered
    target = ProcessMonitorTarget()
