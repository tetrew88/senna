"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.failedUpdateEventMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitorSourceName
    target = EventMonitorTarget()
