"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedRemoveSystemMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSystemMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSystemMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSystemMonitorTag
    target = SystemMonitorTarget()
