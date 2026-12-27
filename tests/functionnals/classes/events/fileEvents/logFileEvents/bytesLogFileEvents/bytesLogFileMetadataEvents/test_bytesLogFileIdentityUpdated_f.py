"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileIdentityUpdated
    target = BytesLogFileTarget()
