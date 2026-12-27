"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTagsUpdated
    target = NetworkMonitorTarget()
