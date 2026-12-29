"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorSaved
    target = ModMonitorTarget()
