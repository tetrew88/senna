"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventReadOnlyError
    target = EventTarget()
