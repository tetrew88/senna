"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorExtraDataUpdated
    target = EventMonitorTarget()
