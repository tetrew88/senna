"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileIdentityUpdated
    target = BytesLogFileTarget()
