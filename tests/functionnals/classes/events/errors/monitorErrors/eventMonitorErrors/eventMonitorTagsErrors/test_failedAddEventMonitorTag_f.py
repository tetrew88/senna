"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedAddEventMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddEventMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddEventMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddEventMonitorTag
    target = EventMonitorTarget()
