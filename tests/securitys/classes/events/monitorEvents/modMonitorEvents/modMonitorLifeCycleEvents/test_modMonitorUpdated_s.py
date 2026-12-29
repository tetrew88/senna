"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorUpdated
    target = ModMonitorTarget()
