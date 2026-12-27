"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorDisabled
    target = SystemMonitorTarget()
