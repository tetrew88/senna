"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileDescriptionUpdated
    target = BytesLogFileTarget()
