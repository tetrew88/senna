"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileMetadataEvent
    target = FileTarget()
