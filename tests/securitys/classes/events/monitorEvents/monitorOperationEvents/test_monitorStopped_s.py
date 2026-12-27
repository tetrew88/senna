"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStopped
    target = MonitorTarget()
