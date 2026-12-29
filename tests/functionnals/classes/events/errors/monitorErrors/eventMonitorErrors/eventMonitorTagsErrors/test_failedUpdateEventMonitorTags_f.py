"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.failedUpdateEventMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitorTags
    target = EventMonitorTarget()
