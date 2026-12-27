"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedUpdateSystemMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemMonitorTags
    target = SystemMonitorTarget()
