"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAppended
    target = BytesConfigFileTarget()
