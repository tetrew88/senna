"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileDescriptionUpdated
    target = BytesFileTarget()
