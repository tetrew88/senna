"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorConformityChecked
    target = DomicileMonitorTarget()