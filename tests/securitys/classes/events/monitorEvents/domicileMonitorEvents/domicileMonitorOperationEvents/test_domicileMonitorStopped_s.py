"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStopped
    target = DomicileMonitorTarget()