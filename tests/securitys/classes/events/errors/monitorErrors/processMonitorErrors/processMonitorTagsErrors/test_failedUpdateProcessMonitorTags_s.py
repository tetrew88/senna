"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedUpdateProcessMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessMonitorTags
    target = ProcessMonitorTarget()
