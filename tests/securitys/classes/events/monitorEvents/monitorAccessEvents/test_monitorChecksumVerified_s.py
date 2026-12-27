"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorChecksumVerified
    target = MonitorTarget()
