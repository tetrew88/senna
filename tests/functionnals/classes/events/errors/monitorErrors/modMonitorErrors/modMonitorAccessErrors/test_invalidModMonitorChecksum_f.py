"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.invalidModMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidModMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidModMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidModMonitorChecksum
    target = ModMonitorTarget()
