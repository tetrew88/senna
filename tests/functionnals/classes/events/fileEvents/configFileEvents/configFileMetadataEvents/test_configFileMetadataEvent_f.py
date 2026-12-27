"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileMetadataEvent
    target = ConfigFileTarget()
