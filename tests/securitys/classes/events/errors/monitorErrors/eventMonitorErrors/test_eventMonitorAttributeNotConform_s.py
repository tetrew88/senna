"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorAttributeNotConform
    target = EventMonitorTarget()
