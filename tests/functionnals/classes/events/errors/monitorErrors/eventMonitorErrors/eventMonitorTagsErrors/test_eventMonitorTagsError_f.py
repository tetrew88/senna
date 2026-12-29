"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorTagsErrors.eventMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTagsError
    target = EventMonitorTarget()
