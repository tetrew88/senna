"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStarted
    target = MonitorTarget()
