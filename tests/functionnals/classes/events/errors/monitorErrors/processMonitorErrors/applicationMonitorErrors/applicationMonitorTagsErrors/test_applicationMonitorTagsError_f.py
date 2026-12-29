"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.applicationMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTagsError
    target = ApplicationMonitorTarget()
