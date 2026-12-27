"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileMetadataEvent
    target = JsonFileTarget()
