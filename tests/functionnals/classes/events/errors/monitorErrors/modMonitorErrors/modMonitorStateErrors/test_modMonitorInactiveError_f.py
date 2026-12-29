"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorInactiveError
    target = ModMonitorTarget()
