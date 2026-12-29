"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedRemoveModMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveModMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveModMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveModMonitorTag
    target = ModMonitorTarget()
