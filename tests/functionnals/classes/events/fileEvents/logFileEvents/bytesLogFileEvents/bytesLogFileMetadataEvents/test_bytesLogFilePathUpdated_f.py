"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFilePathUpdated
    target = BytesLogFileTarget()
