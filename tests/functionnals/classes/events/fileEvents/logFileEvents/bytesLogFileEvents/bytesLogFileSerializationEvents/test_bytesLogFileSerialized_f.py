"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileSerialized
    target = BytesLogFileTarget()
