"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTimeToLiveUpdated
    target = MonitorTarget()
