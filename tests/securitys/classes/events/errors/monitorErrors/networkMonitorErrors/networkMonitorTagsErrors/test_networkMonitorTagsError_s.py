"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.networkMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTagsError
    target = NetworkMonitorTarget()
