"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTagAdded
    target = NetworkMonitorTarget()
