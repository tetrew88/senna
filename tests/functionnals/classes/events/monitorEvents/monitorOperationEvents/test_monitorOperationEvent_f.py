"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorOperationEvent
    target = MonitorTarget()
