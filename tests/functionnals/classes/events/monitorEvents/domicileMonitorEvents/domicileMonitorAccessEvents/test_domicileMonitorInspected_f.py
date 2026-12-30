"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorInspected
    target = DomicileMonitorTarget()