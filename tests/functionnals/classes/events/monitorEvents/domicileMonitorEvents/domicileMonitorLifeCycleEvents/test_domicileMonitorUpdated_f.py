"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorUpdated
    target = DomicileMonitorTarget()