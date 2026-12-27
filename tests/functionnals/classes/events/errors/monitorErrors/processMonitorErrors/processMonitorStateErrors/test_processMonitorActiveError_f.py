"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorActiveError
    target = ProcessMonitorTarget()
