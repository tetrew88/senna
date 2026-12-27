"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileContentUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileContentUpdated
    target = BytesConfigFileTarget()
