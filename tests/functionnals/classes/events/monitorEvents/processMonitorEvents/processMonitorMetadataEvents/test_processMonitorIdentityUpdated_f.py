"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorIdentityUpdated
    target = ProcessMonitorTarget()
