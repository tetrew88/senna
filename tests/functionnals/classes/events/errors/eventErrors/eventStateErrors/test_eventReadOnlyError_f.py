"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventReadOnlyError
    target = EventTarget()
