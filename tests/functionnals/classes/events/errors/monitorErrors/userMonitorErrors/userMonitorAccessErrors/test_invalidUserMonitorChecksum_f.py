"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.invalidUserMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidUserMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidUserMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidUserMonitorChecksum
    target = UserMonitorTarget()
