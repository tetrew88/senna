"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.monitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorAccessDenied
    target = MonitorTarget()
