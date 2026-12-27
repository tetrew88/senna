"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileWritten
    target = JsonConfigFileTarget()
