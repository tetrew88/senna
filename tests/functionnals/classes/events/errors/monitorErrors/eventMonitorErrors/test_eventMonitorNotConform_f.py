"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorNotConform
    target = EventMonitorTarget()
