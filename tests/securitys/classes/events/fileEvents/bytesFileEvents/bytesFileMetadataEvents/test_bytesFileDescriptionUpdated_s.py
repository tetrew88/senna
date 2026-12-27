"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileDescriptionUpdated
    target = BytesFileTarget()
