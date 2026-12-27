"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileIdentityUpdated
    target = BytesFileTarget()
