"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileSourceNameUpdated
    target = BytesLogFileTarget()
