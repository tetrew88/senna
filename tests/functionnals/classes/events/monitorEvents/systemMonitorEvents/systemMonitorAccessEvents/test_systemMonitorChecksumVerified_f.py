"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorChecksumVerified
    target = SystemMonitorTarget()
