"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStateEvent
    target = ProcessMonitorTarget()
