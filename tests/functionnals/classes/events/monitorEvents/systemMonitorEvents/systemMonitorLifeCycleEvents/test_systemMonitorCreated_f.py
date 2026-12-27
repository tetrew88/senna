"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorCreated
    target = SystemMonitorTarget()
