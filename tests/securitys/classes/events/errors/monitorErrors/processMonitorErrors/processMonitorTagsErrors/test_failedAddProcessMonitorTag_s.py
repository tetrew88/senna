"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedAddProcessMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProcessMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProcessMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProcessMonitorTag
    target = ProcessMonitorTarget()
