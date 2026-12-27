"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.invalidMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidMonitorChecksum
    target = MonitorTarget()
