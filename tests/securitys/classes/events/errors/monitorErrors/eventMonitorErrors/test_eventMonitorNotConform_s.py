"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorNotConform
    target = EventMonitorTarget()
