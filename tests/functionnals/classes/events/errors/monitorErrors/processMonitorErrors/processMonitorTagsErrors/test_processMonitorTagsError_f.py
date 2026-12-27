"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.processMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTagsError
    target = ProcessMonitorTarget()
