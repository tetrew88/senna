"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStateEvent
    target = SystemMonitorTarget()
