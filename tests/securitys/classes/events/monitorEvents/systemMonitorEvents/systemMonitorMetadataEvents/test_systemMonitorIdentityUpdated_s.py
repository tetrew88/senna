"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorIdentityUpdated
    target = SystemMonitorTarget()
