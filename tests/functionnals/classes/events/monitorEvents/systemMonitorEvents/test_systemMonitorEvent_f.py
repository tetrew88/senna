"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorEvent
    target = SystemMonitorTarget()
