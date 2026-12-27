"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAppended
    target = JsonConfigFileTarget()
