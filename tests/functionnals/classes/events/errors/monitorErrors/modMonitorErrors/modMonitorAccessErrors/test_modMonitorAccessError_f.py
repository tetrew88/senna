"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorAccessError
    target = ModMonitorTarget()
