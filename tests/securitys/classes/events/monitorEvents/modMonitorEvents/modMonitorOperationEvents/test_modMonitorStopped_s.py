"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStopped
    target = ModMonitorTarget()
