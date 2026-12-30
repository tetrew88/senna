"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorUnlocked
    target = DomicileMonitorTarget()