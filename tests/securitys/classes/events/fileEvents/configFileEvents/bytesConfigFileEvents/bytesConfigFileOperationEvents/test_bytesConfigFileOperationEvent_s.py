"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileOperationEvent
    target = BytesConfigFileTarget()
