"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileWritten
    target = JsonFileTarget()
