"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorDeserialized
    target = ProcessMonitorTarget()
