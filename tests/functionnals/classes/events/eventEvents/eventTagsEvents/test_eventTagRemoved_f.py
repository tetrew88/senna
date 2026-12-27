"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTagRemoved
    target = EventTarget()
