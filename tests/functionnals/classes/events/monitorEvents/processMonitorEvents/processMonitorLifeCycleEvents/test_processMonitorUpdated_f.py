"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorUpdated
    target = ProcessMonitorTarget()
