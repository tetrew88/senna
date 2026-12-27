"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileContentUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileContentUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileContentUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileContentUpdated
    target = JsonFileTarget()
