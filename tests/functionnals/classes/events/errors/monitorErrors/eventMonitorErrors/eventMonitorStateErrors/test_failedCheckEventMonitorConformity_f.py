"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedCheckEventMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventMonitorConformity
    target = EventMonitorTarget()
