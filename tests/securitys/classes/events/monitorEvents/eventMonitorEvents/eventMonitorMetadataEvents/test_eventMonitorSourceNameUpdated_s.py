"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorSourceNameUpdated
    target = EventMonitorTarget()
