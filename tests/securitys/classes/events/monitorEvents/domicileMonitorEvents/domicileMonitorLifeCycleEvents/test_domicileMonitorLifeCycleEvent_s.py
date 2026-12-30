"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorLifeCycleEvent
    target = DomicileMonitorTarget()