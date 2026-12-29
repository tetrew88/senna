"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_repeatedErrorEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RepeatedErrorEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RepeatedErrorEnded
    target = EventMonitorTarget()
