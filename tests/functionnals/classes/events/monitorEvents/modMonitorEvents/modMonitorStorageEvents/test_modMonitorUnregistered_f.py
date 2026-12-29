"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorUnregistered
    target = ModMonitorTarget()
