"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorAccessEvent
    target = DomicileMonitorTarget()