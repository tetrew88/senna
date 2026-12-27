"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventActivated
    target = EventTarget()
