"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorConformityChecked
    target = ProcessMonitorTarget()
