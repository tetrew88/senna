"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedUpdateEventTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventTags
    target = EventTarget()
