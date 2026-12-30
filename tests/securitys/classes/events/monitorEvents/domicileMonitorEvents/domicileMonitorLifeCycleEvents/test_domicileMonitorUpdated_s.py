"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorUpdated
    target = DomicileMonitorTarget()