"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedAddEventTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddEventTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddEventTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddEventTag
    target = EventTarget()
