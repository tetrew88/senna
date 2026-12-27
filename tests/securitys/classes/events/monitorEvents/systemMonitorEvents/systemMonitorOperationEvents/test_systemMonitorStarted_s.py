"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStarted
    target = SystemMonitorTarget()
