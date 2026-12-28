"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTagsEvent
    target = ApplicationTarget()
