"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedCheckEventMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventMonitorConformity
    target = EventMonitorTarget()
