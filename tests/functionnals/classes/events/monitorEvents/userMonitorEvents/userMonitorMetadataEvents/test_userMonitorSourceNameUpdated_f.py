"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorSourceNameUpdated
    target = UserMonitorTarget()
