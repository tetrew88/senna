"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedRemoveProcessMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProcessMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProcessMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProcessMonitorTag
    target = ProcessMonitorTarget()
