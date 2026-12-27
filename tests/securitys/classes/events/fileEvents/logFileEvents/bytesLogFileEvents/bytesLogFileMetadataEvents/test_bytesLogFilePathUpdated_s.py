"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFilePathUpdated
    target = BytesLogFileTarget()
