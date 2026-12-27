"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTagsUpdated
    target = EventTarget()
