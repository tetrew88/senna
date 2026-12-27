"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileDeserialized
    target = BytesLogFileTarget()
