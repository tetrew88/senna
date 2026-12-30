"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStateEvent
    target = DomicileMonitorTarget()