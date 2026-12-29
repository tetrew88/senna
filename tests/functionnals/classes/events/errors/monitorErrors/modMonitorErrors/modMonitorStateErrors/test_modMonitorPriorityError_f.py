"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorPriorityError
    target = ModMonitorTarget()
