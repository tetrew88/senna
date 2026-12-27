"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorLoaded
    target = MonitorTarget()
