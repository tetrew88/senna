"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorDescriptionUpdated
    target = ProcessMonitorTarget()
