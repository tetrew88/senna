"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileSourceNameUpdated
    target = BytesLogFileTarget()
