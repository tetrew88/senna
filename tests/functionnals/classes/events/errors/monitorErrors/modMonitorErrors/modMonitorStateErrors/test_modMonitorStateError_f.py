"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStateError
    target = ModMonitorTarget()
