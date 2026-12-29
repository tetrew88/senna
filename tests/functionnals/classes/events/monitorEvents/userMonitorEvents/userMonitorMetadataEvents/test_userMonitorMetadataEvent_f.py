"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorMetadataEvent
    target = UserMonitorTarget()
