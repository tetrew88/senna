"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorMetadataEvent
    target = MonitorTarget()
