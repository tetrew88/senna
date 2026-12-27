"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileMetadataEvent
    target = BytesFileTarget()
