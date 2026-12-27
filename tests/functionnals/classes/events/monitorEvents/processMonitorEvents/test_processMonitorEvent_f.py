"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorEvent
    target = ProcessMonitorTarget()
