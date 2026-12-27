"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileExtraDataUpdated
    target = BytesLogFileTarget()
