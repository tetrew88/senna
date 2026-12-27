"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorIdentityUpdated
    target = ProcessMonitorTarget()
