"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStateChanged
    target = DomicileMonitorTarget()