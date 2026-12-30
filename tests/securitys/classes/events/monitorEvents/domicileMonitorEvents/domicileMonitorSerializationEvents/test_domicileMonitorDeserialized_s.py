"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorDeserialized
    target = DomicileMonitorTarget()