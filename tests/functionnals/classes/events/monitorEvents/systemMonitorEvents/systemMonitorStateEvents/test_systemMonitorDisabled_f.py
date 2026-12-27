"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorDisabled
    target = SystemMonitorTarget()
