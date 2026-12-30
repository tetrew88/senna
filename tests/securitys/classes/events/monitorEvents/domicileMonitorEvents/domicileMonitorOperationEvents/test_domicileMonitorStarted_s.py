"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStarted
    target = DomicileMonitorTarget()