"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorReadOnlyError
    target = SystemMonitorTarget()
