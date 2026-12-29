"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorDescriptionUpdated
    target = ModMonitorTarget()
