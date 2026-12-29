"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorCreated
    target = ModMonitorTarget()
