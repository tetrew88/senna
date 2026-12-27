"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorReadOnlyError
    target = ProcessMonitorTarget()
