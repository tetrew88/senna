"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTagsEvent
    target = JsonFileTarget()
