"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileMetadataEvent
    target = JsonFileTarget()
