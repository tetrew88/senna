"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedCheckModMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModMonitorConformity
    target = ModMonitorTarget()
