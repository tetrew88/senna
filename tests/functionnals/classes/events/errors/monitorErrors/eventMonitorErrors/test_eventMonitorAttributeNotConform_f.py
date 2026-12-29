"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorAttributeNotConform
    target = EventMonitorTarget()
