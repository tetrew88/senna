"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorCloned
    target = DomicileMonitorTarget()