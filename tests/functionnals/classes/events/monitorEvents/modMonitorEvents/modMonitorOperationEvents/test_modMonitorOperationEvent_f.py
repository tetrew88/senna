"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorOperationEvent
    target = ModMonitorTarget()
