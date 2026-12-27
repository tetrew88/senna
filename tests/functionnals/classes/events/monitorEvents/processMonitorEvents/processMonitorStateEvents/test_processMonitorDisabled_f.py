"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorDisabled
    target = ProcessMonitorTarget()
