"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileDescriptionUpdated
    target = BytesLogFileTarget()
