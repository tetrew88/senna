"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorUnlockedError
    target = ModMonitorTarget()
