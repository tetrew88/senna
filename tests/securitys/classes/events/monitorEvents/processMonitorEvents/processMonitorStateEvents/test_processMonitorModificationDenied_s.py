"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorModificationDenied
    target = ProcessMonitorTarget()
