"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorActivated
    target = SystemMonitorTarget()
