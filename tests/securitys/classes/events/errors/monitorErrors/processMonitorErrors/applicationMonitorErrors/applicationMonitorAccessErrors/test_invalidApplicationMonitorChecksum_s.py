"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.invalidApplicationMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidApplicationMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidApplicationMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
