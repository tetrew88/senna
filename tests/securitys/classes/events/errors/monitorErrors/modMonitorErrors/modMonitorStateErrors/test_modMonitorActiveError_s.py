"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorActiveError
    target = ModMonitorTarget()
