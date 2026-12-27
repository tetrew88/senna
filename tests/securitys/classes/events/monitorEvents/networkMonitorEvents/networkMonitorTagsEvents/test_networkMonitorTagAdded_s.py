"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTagAdded
    target = NetworkMonitorTarget()
