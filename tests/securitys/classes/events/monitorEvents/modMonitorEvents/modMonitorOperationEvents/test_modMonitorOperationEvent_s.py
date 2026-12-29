"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorOperationEvent
    target = ModMonitorTarget()
