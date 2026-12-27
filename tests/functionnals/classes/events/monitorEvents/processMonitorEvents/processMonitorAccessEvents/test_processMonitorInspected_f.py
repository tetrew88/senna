"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorInspected
    target = ProcessMonitorTarget()
