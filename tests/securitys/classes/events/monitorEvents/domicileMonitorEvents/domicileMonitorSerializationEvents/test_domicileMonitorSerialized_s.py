"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorSerialized
    target = DomicileMonitorTarget()