"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorMetadataEvent
    target = ModMonitorTarget()
