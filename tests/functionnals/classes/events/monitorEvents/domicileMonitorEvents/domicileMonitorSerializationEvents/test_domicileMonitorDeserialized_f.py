"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorDeserialized
    target = DomicileMonitorTarget()