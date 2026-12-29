"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventMonitorDescription
    target = EventMonitorTarget()
