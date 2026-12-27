"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileMetadataEvent
    target = FileTarget()
