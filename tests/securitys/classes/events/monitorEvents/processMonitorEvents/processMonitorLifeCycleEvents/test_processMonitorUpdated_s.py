"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorUpdated
    target = ProcessMonitorTarget()
