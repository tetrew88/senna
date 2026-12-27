"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorChecksumVerified
    target = SystemMonitorTarget()
