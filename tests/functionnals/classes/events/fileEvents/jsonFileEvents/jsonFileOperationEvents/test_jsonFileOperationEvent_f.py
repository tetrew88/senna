"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileOperationEvent
    target = JsonFileTarget()
