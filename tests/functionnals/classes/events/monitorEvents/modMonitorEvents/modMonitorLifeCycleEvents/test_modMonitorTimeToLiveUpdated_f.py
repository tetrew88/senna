"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTimeToLiveUpdated
    target = ModMonitorTarget()
