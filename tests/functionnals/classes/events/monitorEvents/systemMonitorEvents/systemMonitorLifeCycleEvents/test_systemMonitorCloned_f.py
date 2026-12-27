"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorCloned
    target = SystemMonitorTarget()
