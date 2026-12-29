"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorDisabled
    target = ModMonitorTarget()
