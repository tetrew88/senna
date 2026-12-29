"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitorIdentity
    target = EventMonitorTarget()
