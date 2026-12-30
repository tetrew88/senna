"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorLoaded
    target = DomicileMonitorTarget()