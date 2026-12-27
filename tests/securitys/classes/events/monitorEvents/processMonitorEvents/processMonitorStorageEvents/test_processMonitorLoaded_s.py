"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorLoaded
    target = ProcessMonitorTarget()
