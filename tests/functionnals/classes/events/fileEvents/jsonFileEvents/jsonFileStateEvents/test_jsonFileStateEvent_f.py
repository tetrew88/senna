"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileStateEvent
    target = JsonFileTarget()
