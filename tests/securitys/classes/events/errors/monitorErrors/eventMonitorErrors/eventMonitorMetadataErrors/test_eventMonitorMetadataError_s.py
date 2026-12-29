"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.eventMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorMetadataError
    target = EventMonitorTarget()
