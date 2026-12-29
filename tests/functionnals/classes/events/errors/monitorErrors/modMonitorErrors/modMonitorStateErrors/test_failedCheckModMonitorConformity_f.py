"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedCheckModMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModMonitorConformity
    target = ModMonitorTarget()
