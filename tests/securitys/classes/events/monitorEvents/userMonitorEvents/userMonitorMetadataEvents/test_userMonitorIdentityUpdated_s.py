"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorIdentityUpdated
    target = UserMonitorTarget()
