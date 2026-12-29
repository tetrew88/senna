"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.invalidEventMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEventMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEventMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEventMonitorChecksum
    target = EventMonitorTarget()
