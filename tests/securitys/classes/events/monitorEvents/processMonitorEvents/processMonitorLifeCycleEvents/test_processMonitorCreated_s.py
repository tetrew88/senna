"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorCreated
    target = ProcessMonitorTarget()
