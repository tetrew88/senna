"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileMetadataEvent
    target = ConfigFileTarget()
