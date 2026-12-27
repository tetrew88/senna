"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedCheckProcessMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessMonitorConformity
    target = ProcessMonitorTarget()
