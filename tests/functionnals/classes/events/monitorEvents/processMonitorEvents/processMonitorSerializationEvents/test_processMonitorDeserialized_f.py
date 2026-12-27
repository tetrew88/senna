"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorDeserialized
    target = ProcessMonitorTarget()
