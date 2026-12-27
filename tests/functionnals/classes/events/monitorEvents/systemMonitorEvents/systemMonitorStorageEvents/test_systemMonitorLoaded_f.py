"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorLoaded
    target = SystemMonitorTarget()
