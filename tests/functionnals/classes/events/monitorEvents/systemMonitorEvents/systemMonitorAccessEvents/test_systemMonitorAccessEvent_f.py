"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorAccessEvent
    target = SystemMonitorTarget()
