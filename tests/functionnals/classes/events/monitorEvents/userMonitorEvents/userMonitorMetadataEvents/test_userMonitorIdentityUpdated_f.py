"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorIdentityUpdated
    target = UserMonitorTarget()
