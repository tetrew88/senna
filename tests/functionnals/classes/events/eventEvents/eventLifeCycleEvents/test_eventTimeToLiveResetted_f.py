"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTimeToLiveResetted
    target = EventTarget()
