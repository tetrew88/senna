"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorConformityChecked
    target = ProcessMonitorTarget()
