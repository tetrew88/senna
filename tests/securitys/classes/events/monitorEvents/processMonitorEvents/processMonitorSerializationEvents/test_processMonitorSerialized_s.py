"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorSerialized
    target = ProcessMonitorTarget()
