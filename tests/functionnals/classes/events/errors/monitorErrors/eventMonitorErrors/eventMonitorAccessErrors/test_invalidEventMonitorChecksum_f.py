"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.invalidEventMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEventMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEventMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidEventMonitorChecksum
    target = EventMonitorTarget()
