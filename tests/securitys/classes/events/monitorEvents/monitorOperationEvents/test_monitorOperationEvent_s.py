"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorOperationEvent
    target = MonitorTarget()
