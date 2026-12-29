"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.applicationMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTagsError
    target = ApplicationMonitorTarget()
