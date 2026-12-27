"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.systemMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTagsError
    target = SystemMonitorTarget()
