"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorSourceNameUpdated
    target = ProcessMonitorTarget()
