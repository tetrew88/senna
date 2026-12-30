"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorCreated
    target = DomicileMonitorTarget()