"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedUpdateApplicationMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationMonitorTags
    target = ApplicationMonitorTarget()
