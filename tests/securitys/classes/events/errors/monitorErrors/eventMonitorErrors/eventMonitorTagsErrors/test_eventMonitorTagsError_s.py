"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.eventMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTagsError
    target = EventMonitorTarget()
