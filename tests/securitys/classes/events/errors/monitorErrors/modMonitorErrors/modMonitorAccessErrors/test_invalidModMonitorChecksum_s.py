"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.invalidModMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidModMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidModMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidModMonitorChecksum
    target = ModMonitorTarget()
