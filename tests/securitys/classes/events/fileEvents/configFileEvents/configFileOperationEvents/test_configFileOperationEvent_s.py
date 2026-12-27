"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileOperationEvent
    target = ConfigFileTarget()
