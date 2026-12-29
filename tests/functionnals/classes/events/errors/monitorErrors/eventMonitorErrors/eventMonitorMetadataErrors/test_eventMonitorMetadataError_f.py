"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorMetadataErrors.eventMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorMetadataError
    target = EventMonitorTarget()
