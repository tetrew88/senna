"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorPriorityChanged
    target = DomicileMonitorTarget()