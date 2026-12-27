"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileMetadataEvent
    target = BytesConfigFileTarget()
