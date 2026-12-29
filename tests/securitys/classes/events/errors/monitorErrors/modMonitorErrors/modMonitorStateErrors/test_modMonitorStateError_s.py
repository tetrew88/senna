"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorStateError
    target = ModMonitorTarget()
