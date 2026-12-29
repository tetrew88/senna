"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorIdentityUpdated
    target = EventMonitorTarget()
