"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorMetadataEvent
    target = DomicileMonitorTarget()