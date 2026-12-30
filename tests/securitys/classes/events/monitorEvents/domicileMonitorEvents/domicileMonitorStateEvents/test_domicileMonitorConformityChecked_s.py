"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorConformityChecked
    target = DomicileMonitorTarget()