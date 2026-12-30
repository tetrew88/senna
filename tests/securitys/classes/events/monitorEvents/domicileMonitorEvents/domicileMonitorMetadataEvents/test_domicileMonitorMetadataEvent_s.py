"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorMetadataEvent
    target = DomicileMonitorTarget()