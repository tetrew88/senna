"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStopped
    target = DomicileMonitorTarget()