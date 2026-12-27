"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.invalidSystemMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSystemMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSystemMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSystemMonitorChecksum
    target = SystemMonitorTarget()
