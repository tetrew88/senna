"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileAccessEvent
    target = JsonFileTarget()
