"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorDescriptionUpdated
    target = UserMonitorTarget()
