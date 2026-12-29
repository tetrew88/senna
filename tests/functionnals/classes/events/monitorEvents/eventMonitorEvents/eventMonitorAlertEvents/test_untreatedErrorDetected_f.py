"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import *
from tests.commons.commonTargetEventTests_f import *

class Test_untreatedErrorDetected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UntreatedErrorDetected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UntreatedErrorDetected
    target = EventMonitorTarget()
