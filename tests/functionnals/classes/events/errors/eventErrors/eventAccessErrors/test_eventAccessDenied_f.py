"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventAccessDenied
    target = EventTarget()
