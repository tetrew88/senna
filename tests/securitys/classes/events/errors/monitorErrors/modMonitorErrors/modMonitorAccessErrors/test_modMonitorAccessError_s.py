"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorAccessError
    target = ModMonitorTarget()
