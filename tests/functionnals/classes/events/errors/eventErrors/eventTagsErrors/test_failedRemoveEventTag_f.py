"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedRemoveEventTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveEventTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveEventTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveEventTag
    target = EventTarget()
