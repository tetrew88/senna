"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedRemoveEventMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveEventMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveEventMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveEventMonitorTag
    target = EventMonitorTarget()
