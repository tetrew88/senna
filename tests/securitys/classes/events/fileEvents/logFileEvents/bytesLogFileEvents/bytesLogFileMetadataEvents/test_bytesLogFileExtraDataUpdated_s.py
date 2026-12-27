"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileExtraDataUpdated
    target = BytesLogFileTarget()
