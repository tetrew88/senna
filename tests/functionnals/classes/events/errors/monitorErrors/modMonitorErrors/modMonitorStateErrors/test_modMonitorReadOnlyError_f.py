"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorReadOnlyError
    target = ModMonitorTarget()
