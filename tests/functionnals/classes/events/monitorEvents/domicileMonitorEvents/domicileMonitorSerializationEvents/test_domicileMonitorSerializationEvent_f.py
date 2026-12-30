"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorSerializationEvent
    target = DomicileMonitorTarget()