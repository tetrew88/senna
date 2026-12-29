"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorExtraDataUpdated
    target = UserMonitorTarget()
