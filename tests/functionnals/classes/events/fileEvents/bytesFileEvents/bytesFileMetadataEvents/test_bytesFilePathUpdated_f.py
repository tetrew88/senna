"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFilePathUpdated
    target = BytesFileTarget()
