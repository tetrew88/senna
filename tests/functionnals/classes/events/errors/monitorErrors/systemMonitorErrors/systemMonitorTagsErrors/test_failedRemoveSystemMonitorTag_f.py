"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedRemoveSystemMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSystemMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSystemMonitorTag
    target = SystemMonitorTarget()
