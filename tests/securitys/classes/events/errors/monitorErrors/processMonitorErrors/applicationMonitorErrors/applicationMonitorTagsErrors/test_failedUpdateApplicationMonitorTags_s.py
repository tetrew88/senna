"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedUpdateApplicationMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationMonitorTags
    target = ApplicationMonitorTarget()
