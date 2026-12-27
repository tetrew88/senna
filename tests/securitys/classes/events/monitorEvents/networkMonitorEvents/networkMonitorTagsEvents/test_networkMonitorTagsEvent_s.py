"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTagsEvent
    target = NetworkMonitorTarget()
