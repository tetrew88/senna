"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorInitialized
    target = DomicileMonitorTarget()