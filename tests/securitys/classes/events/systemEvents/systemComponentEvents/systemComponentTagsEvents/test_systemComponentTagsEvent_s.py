"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTagsEvent
    target = SystemComponentTarget()
