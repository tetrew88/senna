"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedRemoveEventMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveEventMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveEventMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveEventMonitorTag
    target = EventMonitorTarget()
