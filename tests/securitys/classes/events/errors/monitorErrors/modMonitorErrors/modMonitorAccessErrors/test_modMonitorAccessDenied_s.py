"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorAccessDenied
    target = ModMonitorTarget()
