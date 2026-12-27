"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStateEvent
    target = SystemMonitorTarget()
