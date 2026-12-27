"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileEvent
    target = JsonFileTarget()
