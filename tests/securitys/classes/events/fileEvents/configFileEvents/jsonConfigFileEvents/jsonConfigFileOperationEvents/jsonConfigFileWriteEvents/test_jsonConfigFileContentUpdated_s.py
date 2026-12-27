"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileContentUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileContentUpdated
    target = JsonConfigFileTarget()
