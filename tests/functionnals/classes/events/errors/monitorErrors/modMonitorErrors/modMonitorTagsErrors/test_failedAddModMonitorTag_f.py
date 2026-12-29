"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedAddModMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddModMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddModMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddModMonitorTag
    target = ModMonitorTarget()
