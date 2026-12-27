"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorEvent
    target = ProcessMonitorTarget()
