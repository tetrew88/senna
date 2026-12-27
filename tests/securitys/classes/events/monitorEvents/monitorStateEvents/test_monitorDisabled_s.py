"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorDisabled
    target = MonitorTarget()
