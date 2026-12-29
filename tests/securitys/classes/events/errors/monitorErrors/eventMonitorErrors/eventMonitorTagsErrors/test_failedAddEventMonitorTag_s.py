"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedAddEventMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddEventMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddEventMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddEventMonitorTag
    target = EventMonitorTarget()
