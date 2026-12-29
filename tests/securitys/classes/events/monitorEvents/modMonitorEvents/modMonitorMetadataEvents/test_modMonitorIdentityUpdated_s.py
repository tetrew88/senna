"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorIdentityUpdated
    target = ModMonitorTarget()
