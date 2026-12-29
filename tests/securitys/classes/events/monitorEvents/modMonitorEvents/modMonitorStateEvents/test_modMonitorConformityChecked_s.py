"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorConformityChecked
    target = ModMonitorTarget()
