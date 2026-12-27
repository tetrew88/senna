"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTagsEvent
    target = SystemTarget()
