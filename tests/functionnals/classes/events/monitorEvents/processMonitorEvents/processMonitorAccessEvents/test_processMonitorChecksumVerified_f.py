"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorChecksumVerified
    target = ProcessMonitorTarget()
