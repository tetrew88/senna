"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStateChanged
    target = DomicileMonitorTarget()