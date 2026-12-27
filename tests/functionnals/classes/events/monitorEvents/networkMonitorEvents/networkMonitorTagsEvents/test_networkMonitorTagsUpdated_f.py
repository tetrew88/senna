"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorTagsEvents.networkMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTagsUpdated
    target = NetworkMonitorTarget()
