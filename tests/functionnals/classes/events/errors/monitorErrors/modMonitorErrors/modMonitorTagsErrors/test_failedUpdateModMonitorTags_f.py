"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedUpdateModMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitorTags
    target = ModMonitorTarget()
