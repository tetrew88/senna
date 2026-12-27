"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStateEvent
    target = ProcessMonitorTarget()
