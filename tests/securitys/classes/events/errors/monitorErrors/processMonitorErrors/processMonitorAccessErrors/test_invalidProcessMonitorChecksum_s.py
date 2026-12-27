"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.invalidProcessMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProcessMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProcessMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProcessMonitorChecksum
    target = ProcessMonitorTarget()
