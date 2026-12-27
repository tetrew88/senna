"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileWritten
    target = ConfigFileTarget()
