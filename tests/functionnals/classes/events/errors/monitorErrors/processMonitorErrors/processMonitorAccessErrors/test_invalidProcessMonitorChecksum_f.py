"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.invalidProcessMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProcessMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProcessMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProcessMonitorChecksum
    target = ProcessMonitorTarget()
