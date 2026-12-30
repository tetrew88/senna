"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorOperationEvent
    target = DomicileMonitorTarget()