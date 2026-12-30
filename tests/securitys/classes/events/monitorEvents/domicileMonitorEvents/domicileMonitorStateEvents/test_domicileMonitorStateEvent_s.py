"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStateEvent
    target = DomicileMonitorTarget()