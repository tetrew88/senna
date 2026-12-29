"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorDescriptionUpdated
    target = EventMonitorTarget()
