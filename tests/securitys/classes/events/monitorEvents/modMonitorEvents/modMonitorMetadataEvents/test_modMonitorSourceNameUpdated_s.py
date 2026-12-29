"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorSourceNameUpdated
    target = ModMonitorTarget()
