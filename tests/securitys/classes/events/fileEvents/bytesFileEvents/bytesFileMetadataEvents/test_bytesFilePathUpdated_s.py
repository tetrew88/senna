"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFilePathUpdated
    target = BytesFileTarget()
