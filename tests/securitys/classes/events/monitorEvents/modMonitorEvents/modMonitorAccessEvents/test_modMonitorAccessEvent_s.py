"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorAccessEvent
    target = ModMonitorTarget()
