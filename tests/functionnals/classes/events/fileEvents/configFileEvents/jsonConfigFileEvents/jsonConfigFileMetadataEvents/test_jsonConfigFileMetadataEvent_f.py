"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileMetadataEvent
    target = JsonConfigFileTarget()
