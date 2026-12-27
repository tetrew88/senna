"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorUpdated
    target = SystemMonitorTarget()
