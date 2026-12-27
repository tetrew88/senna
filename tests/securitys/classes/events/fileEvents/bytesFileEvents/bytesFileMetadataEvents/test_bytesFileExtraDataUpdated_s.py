"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileExtraDataUpdated
    target = BytesFileTarget()
