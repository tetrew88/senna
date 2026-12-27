"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTagRemoved
    target = NetworkMonitorTarget()
