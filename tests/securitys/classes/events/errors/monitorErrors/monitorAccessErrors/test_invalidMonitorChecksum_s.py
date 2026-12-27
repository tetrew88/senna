"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.invalidMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidMonitorChecksum
    target = MonitorTarget()
