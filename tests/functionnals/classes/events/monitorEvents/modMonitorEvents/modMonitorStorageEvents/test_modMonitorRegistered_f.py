"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorRegistered
    target = ModMonitorTarget()
