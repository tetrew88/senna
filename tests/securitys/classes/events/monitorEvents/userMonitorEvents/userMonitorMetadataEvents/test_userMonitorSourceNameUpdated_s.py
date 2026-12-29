"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorSourceNameUpdated
    target = UserMonitorTarget()
