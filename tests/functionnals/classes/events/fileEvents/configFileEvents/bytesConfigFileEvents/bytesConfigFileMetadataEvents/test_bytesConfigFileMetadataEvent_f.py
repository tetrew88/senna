"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileMetadataEvent
    target = BytesConfigFileTarget()
