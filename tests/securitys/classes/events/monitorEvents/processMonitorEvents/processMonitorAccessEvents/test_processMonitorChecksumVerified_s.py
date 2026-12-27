"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorChecksumVerified
    target = ProcessMonitorTarget()
