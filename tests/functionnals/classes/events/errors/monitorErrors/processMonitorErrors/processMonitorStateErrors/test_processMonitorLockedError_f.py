"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorLockedError
    target = ProcessMonitorTarget()
