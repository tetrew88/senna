"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedRemoveEventTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveEventTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveEventTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveEventTag
    target = EventTarget()
