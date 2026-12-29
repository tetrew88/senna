"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitorDescription
    target = EventMonitorTarget()
