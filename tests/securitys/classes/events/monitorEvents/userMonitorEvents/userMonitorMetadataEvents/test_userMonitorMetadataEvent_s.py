"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorMetadataEvent
    target = UserMonitorTarget()
