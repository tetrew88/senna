"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorError
    target = ModMonitorTarget()
