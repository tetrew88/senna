"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStateError
    target = ProcessMonitorTarget()
