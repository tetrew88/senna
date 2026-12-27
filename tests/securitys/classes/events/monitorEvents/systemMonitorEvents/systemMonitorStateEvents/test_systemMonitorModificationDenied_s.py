"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorModificationDenied
    target = SystemMonitorTarget()
