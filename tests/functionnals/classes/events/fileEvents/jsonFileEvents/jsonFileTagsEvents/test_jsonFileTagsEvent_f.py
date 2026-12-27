"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTagsEvent
    target = JsonFileTarget()
