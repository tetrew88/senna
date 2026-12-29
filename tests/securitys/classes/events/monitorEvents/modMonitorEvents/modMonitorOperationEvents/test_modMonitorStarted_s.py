"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStarted
    target = ModMonitorTarget()
