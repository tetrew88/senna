"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorExtraDataUpdated
    target = SystemMonitorTarget()
