"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedAddProcessMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProcessMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProcessMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProcessMonitorTag
    target = ProcessMonitorTarget()
