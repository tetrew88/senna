"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTagAdded
    target = EventTarget()
