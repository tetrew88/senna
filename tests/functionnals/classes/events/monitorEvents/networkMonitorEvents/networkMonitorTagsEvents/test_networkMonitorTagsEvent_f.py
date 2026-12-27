"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTagsEvent
    target = NetworkMonitorTarget()
