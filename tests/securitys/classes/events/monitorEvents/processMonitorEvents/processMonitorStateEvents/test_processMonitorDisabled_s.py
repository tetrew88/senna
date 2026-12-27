"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorDisabled
    target = ProcessMonitorTarget()
