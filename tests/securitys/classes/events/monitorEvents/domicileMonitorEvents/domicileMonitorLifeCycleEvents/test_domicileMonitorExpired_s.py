"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorExpired
    target = DomicileMonitorTarget()