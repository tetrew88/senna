"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorChecksumVerified
    target = ModMonitorTarget()
