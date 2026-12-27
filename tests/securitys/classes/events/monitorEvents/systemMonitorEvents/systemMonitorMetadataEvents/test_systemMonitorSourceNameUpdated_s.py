"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorSourceNameUpdated
    target = SystemMonitorTarget()
