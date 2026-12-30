"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorLocked
    target = DomicileMonitorTarget()