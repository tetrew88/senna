"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTimeToLiveUpdated
    target = ModMonitorTarget()
