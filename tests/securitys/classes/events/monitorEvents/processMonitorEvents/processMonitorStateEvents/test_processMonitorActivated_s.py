"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorActivated
    target = ProcessMonitorTarget()
