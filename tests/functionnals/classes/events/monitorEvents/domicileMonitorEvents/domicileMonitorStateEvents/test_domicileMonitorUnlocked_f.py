"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorUnlocked
    target = DomicileMonitorTarget()