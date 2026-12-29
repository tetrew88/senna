"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorMetadataEvent
    target = ApplicationMonitorTarget()
