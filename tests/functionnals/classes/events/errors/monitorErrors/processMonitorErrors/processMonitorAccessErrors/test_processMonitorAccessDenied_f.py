"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorAccessDenied
    target = ProcessMonitorTarget()
