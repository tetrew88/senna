"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorLoaded
    target = ModMonitorTarget()
