"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorAccessDenied
    target = ModMonitorTarget()
