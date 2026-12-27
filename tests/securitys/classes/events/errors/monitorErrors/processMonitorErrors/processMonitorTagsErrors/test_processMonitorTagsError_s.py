"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.processMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTagsError
    target = ProcessMonitorTarget()
