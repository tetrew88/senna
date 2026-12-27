"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAppended
    target = ConfigFileTarget()
