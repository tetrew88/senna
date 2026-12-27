"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorInspected
    target = MonitorTarget()
