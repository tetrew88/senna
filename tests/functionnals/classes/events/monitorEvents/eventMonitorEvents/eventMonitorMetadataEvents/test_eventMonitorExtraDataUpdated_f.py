"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorExtraDataUpdated
    target = EventMonitorTarget()
