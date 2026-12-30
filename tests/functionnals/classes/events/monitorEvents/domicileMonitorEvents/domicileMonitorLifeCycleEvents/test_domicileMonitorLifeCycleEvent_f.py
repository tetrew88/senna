"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorLifeCycleEvent
    target = DomicileMonitorTarget()