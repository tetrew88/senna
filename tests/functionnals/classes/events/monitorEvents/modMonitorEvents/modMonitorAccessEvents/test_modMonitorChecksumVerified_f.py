"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorChecksumVerified
    target = ModMonitorTarget()
