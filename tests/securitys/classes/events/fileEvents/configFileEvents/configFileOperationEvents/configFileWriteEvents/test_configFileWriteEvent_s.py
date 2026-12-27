"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileWriteEvent
    target = ConfigFileTarget()
