"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorPriorityError
    target = ModMonitorTarget()
