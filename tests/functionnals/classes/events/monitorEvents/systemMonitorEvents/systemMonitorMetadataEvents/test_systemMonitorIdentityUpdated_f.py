"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorIdentityUpdated
    target = SystemMonitorTarget()
