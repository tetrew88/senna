"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorEvent
    target = ModMonitorTarget()
