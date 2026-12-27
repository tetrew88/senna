"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.eventTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTagsError
    target = EventTarget()
