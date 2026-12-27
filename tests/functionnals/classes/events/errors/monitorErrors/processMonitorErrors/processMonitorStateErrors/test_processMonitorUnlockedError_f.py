"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorUnlockedError
    target = ProcessMonitorTarget()
