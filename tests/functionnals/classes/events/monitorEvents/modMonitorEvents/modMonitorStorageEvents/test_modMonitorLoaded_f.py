"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorLoaded
    target = ModMonitorTarget()
