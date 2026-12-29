"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_untreatedErrorEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UntreatedErrorEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UntreatedErrorEnded
    target = EventMonitorTarget()
