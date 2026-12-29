"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorExtraDataUpdated
    target = ModMonitorTarget()
