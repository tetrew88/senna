"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileExtraDataUpdated
    target = BytesFileTarget()
