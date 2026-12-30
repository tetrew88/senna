"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorSaved
    target = DomicileMonitorTarget()