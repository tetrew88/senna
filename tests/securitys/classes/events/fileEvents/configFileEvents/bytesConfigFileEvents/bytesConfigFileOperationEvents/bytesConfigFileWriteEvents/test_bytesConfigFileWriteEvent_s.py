"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileWriteEvent
    target = BytesConfigFileTarget()
