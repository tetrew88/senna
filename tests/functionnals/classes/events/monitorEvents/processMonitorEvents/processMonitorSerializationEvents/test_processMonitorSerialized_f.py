"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorSerialized
    target = ProcessMonitorTarget()
