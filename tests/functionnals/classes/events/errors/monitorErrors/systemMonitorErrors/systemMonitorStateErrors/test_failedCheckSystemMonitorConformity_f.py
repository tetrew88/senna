"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedCheckSystemMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemMonitorConformity
    target = SystemMonitorTarget()
