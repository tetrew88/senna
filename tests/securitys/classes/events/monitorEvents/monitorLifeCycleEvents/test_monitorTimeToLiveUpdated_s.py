"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTimeToLiveUpdated
    target = MonitorTarget()
