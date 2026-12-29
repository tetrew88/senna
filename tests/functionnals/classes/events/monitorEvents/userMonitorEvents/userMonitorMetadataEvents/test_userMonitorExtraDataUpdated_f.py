"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorExtraDataUpdated
    target = UserMonitorTarget()
