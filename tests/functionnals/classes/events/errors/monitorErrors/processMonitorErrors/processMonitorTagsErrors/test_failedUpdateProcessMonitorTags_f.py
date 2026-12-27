"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedUpdateProcessMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessMonitorTags
    target = ProcessMonitorTarget()
