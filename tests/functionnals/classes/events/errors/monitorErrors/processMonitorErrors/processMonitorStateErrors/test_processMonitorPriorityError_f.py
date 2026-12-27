"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorPriorityError
    target = ProcessMonitorTarget()
