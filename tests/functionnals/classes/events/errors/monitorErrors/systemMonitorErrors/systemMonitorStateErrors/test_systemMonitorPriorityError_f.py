"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorPriorityError
    target = SystemMonitorTarget()
