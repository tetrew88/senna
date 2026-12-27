"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.systemMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorAccessDenied
    target = SystemMonitorTarget()
