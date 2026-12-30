"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorEvent
    target = DomicileMonitorTarget()