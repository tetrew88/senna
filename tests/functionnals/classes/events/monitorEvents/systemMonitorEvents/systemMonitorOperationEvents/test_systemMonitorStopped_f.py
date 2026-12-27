"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStopped
    target = SystemMonitorTarget()
