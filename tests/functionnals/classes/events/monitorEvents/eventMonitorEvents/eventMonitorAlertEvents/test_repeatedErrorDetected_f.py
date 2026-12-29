"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import *
from tests.commons.commonTargetEventTests_f import *

class Test_repeatedErrorDetected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RepeatedErrorDetected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RepeatedErrorDetected
    target = EventMonitorTarget()
