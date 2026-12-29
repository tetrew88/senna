"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorReadOnlyError
    target = ModMonitorTarget()
