"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.networkMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTagsError
    target = NetworkMonitorTarget()
