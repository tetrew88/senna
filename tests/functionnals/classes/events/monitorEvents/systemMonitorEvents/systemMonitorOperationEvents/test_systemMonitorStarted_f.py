"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStarted
    target = SystemMonitorTarget()
