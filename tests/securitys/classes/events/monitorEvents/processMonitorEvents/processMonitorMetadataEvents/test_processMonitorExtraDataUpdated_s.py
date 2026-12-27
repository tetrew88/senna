"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorExtraDataUpdated
    target = ProcessMonitorTarget()
