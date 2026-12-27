"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileWriteEvent
    target = JsonFileTarget()
