"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorExpired
    target = DomicileMonitorTarget()