"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorDescriptionUpdated
    target = UserMonitorTarget()
