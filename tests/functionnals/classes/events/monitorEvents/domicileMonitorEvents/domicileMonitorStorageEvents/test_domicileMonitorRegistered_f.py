"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorRegistered
    target = DomicileMonitorTarget()