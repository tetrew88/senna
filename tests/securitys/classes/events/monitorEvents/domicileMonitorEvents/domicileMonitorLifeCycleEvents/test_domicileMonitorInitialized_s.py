"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorInitialized
    target = DomicileMonitorTarget()