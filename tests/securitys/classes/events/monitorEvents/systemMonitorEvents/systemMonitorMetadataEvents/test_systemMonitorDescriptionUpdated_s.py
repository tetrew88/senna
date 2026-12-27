"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorDescriptionUpdated
    target = SystemMonitorTarget()
