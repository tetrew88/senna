"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAppended
    target = JsonFileTarget()
