"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedRemoveProcessMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProcessMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProcessMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProcessMonitorTag
    target = ProcessMonitorTarget()
