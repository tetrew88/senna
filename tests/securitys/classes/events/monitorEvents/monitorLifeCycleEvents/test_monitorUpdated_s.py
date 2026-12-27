"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorUpdated
    target = MonitorTarget()
