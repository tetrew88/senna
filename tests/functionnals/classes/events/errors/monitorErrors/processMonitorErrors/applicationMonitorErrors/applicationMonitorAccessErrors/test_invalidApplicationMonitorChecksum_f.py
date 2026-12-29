"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.invalidApplicationMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidApplicationMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidApplicationMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
