"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTagRemoved
    target = NetworkMonitorTarget()
