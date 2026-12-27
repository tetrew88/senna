"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.eventTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTagsError
    target = EventTarget()
