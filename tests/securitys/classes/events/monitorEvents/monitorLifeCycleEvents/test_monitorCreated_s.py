"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorCreated
    target = MonitorTarget()
