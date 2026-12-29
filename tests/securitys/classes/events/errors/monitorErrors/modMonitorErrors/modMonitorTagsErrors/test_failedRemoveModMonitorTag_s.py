"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedRemoveModMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveModMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveModMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveModMonitorTag
    target = ModMonitorTarget()
