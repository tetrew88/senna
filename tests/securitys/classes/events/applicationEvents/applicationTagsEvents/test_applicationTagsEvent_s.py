"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTagsEvent
    target = ApplicationTarget()
