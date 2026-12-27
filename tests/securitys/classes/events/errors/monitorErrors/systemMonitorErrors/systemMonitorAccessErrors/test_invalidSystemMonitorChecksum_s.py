"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.invalidSystemMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSystemMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSystemMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSystemMonitorChecksum
    target = SystemMonitorTarget()
