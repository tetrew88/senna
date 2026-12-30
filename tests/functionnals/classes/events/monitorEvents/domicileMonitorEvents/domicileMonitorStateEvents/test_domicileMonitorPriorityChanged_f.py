"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorPriorityChanged
    target = DomicileMonitorTarget()