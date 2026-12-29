"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorLockedError
    target = ModMonitorTarget()
