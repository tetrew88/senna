"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTagsUpdated
    target = SystemMonitorTarget()
