"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedAddEventTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddEventTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddEventTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddEventTag
    target = EventTarget()
