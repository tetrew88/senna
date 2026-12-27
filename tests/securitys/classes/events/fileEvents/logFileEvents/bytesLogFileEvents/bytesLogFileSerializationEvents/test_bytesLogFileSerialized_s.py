"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileSerialized
    target = BytesLogFileTarget()
