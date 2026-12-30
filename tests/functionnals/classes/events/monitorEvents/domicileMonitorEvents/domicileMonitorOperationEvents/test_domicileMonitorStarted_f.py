"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStarted
    target = DomicileMonitorTarget()