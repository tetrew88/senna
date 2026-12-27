"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTagsEvent
    target = ProcessTarget()
