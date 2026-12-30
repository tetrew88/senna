"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorDisabled
    target = DomicileMonitorTarget()