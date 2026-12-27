"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileSourceNameUpdated
    target = BytesFileTarget()
