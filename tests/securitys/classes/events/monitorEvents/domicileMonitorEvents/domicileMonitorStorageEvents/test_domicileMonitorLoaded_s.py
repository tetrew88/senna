"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorLoaded
    target = DomicileMonitorTarget()