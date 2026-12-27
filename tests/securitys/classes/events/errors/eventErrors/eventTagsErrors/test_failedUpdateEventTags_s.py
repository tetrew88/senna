"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedUpdateEventTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventTags
    target = EventTarget()
