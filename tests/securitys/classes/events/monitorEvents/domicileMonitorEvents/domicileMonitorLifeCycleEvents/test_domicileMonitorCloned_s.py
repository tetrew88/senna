"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorCloned
    target = DomicileMonitorTarget()