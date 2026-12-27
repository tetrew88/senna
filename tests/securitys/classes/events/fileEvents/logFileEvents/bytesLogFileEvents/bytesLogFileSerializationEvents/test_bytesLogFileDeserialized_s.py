"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileDeserialized
    target = BytesLogFileTarget()
