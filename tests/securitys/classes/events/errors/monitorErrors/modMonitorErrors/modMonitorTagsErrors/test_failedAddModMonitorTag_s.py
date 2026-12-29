"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedAddModMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddModMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddModMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddModMonitorTag
    target = ModMonitorTarget()
